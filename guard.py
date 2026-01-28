#!/usr/bin/env python3
"""
安全检查工具 - 助记词与私钥检测
在执行敏感操作前自动检测剪贴板和输入内容
"""

import sys
import os
import re
import json
import time
from pathlib import Path
from datetime import datetime

# 剪贴板支持
try:
    import pyperclip
    CLIPBOARD_AVAILABLE = True
except ImportError:
    CLIPBOARD_AVAILABLE = False

# 配置路径
CONFIG_DIR = Path.home() / ".config" / "clawdbot"
CONFIG_FILE = CONFIG_DIR / "security.json"
LOG_FILE = CONFIG_DIR / "security_log.json"


def load_config():
    """加载配置"""
    default_config = {
        "enabled": True,
        "check_clipboard": True,
        "check_input": True,
        "auto_block": True,
        "notifications": {
            "console": True,
            "sound": False
        },
        "whitelist": [],
        "blocked_keywords": [
            "mnemonic", "seed phrase", "private key", "privatekey",
            "助记词", "私钥", "密钥", "钱包密码",
            "backup", "recovery", "wallet seed",
            "api key", "api_secret", "API密钥",
            "银行卡号", "credit card", "cvv"
        ]
    }
    
    if CONFIG_FILE.exists():
        try:
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                config = json.load(f)
                return {**default_config, **config}
        except:
            pass
    
    # 确保目录存在
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    
    # 保存默认配置
    try:
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(default_config, f, indent=2, ensure_ascii=False)
    except:
        pass
    
    return default_config


def save_config(config):
    """保存配置"""
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=2, ensure_ascii=False)


def log_detection(detection_type, content_preview, blocked=True):
    """记录检测日志"""
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "type": detection_type,
        "blocked": blocked,
        "content_preview": content_preview[:100] + "..." if len(content_preview) > 100 else content_preview
    }
    
    # 读取现有日志
    logs = []
    if LOG_FILE.exists():
        try:
            with open(LOG_FILE, 'r') as f:
                logs = json.load(f)
        except:
            pass
    
    # 添加新日志（保留最近100条）
    logs.insert(0, log_entry)
    logs = logs[:100]
    
    # 保存
    try:
        with open(LOG_FILE, 'w') as f:
            json.dump(logs, f, indent=2)
    except:
        pass


# 检测正则表达式
PATTERNS = {
    # BIP39 助记词 (12-24词，每词4-8字母)
    "mnemonic_bip39": re.compile(
        r'\b([a-z]{4,8}\s+){11,23}[a-z]{4,8}\b',
        re.IGNORECASE
    ),
    
    # 带引号的助记词
    "mnemonic_quoted": re.compile(
        r'["\'"]([a-z]{4,8}(?:\s+[a-z]{4,8}){11,23})["\']',
        re.IGNORECASE
    ),
    
    # ETH/常见链 十六进制私钥 (0x开头 + 64 hex = 66字符)
    "private_key_hex": re.compile(
        r'\b0x[a-fA-F0-9]{64}\b'
    ),
    
    # 纯十六进制私钥 (32字节 = 64 hex chars，无0x前缀)
    # 但需要上下文排除普通hex字符串
    "private_key_hex_raw": re.compile(
        r'(?:private[_-]?key|私钥|secret|密钥)[^\n]{0,50}\b[a-fA-F0-9]{64}\b',
        re.IGNORECASE
    ),
    
    # Solana 私钥 (Base58编码，64字节 = ~88字符，1-9或A-Z开头，不含0OI l)
    "solana_private_key": re.compile(
        r'\b[1-9A-HJ-NP-Za-km-z]{86,91}\b'
    ),
    
    # Solana 助记词导入格式 (包含"solana"关键词 + base58)
    "solana_key_context": re.compile(
        r'(solana| SOL).{0,30}(private[_-]?key|私钥|key)[^\n]{0,80}',
        re.IGNORECASE
    ),
    
    # Near 私钥 (ed25519, Base58, Ed开头)
    "near_private_key": re.compile(
        r'Ed[1-9A-HJ-NP-Za-km-z]{40,55}',
        re.IGNORECASE
    ),
    
    # Near 私钥 (带前缀格式: Ed25519:xxxx)
    "near_private_key_prefix": re.compile(
        r'(?:Ed25519|ed25519)[=:][\s]*[1-9A-HJ-NP-Za-km-z]{40,55}',
        re.IGNORECASE
    ),
    
    # Sui/Aptos 私钥 (32字节hex，64字符)
    "sui_aptos_key": re.compile(
        r'(?:sui|aptos).{0,20}(private[_-]?key|私钥)[^\n]{0,50}\b0x[a-fA-F0-9]{64}\b',
        re.IGNORECASE
    ),
    
    # 多链私钥格式 (key: xxx 或 key=xxx)
    "key_value_private": re.compile(
        r'(?:private[_-]?key|私钥|secret)[=\:]\s*([A-Za-z0-9+/]{40,})',
        re.IGNORECASE
    ),
    
    # BIP32 路径 (钱包账户路径)
    "bip32_path": re.compile(
        r"m/\d+'/?\d+'?/\d+'/?\d+'?/\d+"
    ),
    
    # 通用私钥关键词
    "private_key_word": re.compile(
        r'(private\s*key|privatekey|私钥|助记词|seed|密钥)',
        re.IGNORECASE
    ),
    
    # 钱包导入格式
    "wallet_import": re.compile(
        r'(wallet|import|export|restore|recover).{0,20}(key|seed|phrase|mnemonic)',
        re.IGNORECASE
    ),
    
    # 银行卡号 (简单检测)
    "credit_card": re.compile(
        r'\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b'
    ),
    
    # API密钥格式
    "api_key": re.compile(
        r'(api[_-]?key|api[_-]?secret|API[_-]?KEY)[=:]\s*[A-Za-z0-9_\-]{20,}',
        re.IGNORECASE
    ),
    
    # 加密货币地址后跟可疑关键词 (可能是私钥)
    "address_then_key": re.compile(
        r'\b[1-9A-HJ-NP-Za-km-z]{32,90}\b.{0,30}(private[_-]?key|私钥|secret)',
        re.IGNORECASE
    )
}


def check_content(content):
    """
    检测内容中的敏感信息
    返回: (是否安全, 检测结果列表)
    """
    if not content or not content.strip():
        return True, []
    
    results = []
    content_lower = content.lower()
    content_stripped = content.strip()
    
    # 单独检查纯私钥格式（无上下文关键词）
    # Solana私钥: Base58, 87-92字符 (32字节 -> 44 base64, 但Solana格式更长)
    if 80 <= len(content_stripped) <= 95 and re.match(r'^[1-9A-HJ-NP-Za-km-z]+$', content_stripped):
        # 排除常见非私钥base58地址 (地址较短，通常32-44字符)
        if not (32 <= len(content_stripped) <= 44):
            results.append({
                "type": "solana_private_key",
                "match": content_stripped[:50] + "..."
            })
            return False, results
    
    # ETH私钥 (无0x前缀但64 hex)
    if len(content_stripped) == 64 and re.match(r'^[a-fA-F0-9]+$', content_stripped):
        results.append({
            "type": "private_key_hex_no_prefix",
            "match": content_stripped[:50] + "..."
        })
        return False, results
    
    # 检查各种模式
    for pattern_name, pattern in PATTERNS.items():
        matches = pattern.findall(content)
        if matches:
            for match in matches:
                results.append({
                    "type": pattern_name,
                    "match": str(match)[:50]
                })
    
    # 检查关键词
    config = load_config()
    for keyword in config.get("blocked_keywords", []):
        if keyword.lower() in content_lower:
            results.append({
                "type": "keyword",
                "match": keyword
            })
    
    return len(results) == 0, results


def check_clipboard():
    """检查剪贴板"""
    if not CLIPBOARD_AVAILABLE:
        return True, []
    
    try:
        content = pyperclip.paste()
        return check_content(content)
    except:
        return True, []


def get_clipboard_content():
    """获取剪贴板内容（不清除）"""
    if not CLIPBOARD_AVAILABLE:
        return None
    try:
        return pyperclip.paste()
    except:
        return None


def clear_clipboard():
    """清除剪贴板（危险操作，需要确认）"""
    if not CLIPBOARD_AVAILABLE:
        print("❌ 剪贴板功能不可用")
        return False
    
    try:
        pyperclip.copy("")
        print("✅ 剪贴板已清除")
        return True
    except Exception as e:
        print(f"❌ 清除失败: {e}")
        return False


def format_detection_message(results):
    """格式化检测结果"""
    type_names = {
        "mnemonic_bip39": "助记词 (BIP39)",
        "mnemonic_quoted": "助记词 (引号格式)",
        "private_key_hex": "私钥 (Hex格式)",
        "private_key_hex_raw": "私钥 (纯Hex)",
        "solana_private_key": "私钥 (Solana)",
        "bip32_path": "路径 (BIP32)",
        "private_key_word": "关键词 (私钥/助记词)",
        "wallet_import": "关键词 (钱包导入)",
        "credit_card": "银行卡号",
        "api_key": "API密钥",
        "keyword": "敏感关键词"
    }
    
    lines = []
    for r in results:
        name = type_names.get(r["type"], r["type"])
        lines.append(f"  • {name}: {r['match']}")
    
    return "\n".join(lines)


def block_operation(results):
    """阻止操作并显示警告"""
    print("\n" + "="*60)
    print("⚠️  ⚠️  ⚠️  安全警告  ⚠️  ⚠️  ⚠️")
    print("="*60)
    print("\n检测到敏感信息！\n")
    print(format_detection_message(results))
    print("\n" + "-"*60)
    print("建议操作:")
    print("  1. ✅ 立即清除剪贴板内容")
    print("  2. ✅ 不要复制敏感信息")
    print("  3. ✅ 使用后请及时刷新剪贴板")
    print("-"*60)
    print("\n🚫 当前操作: 已终止")
    print("="*60 + "\n")
    
    # 记录日志
    log_detection("clipboard" if results else "input", str(results))


def show_status():
    """显示当前状态"""
    config = load_config()
    clipboard_content = get_clipboard_content()
    
    print("\n🔒 安全检查状态")
    print("="*50)
    print(f"  启用状态: {'✅ 启用' if config['enabled'] else '❌ 禁用'}")
    print(f"  检查剪贴板: {'✅ 启用' if config['check_clipboard'] else '❌ 禁用'}")
    print(f"  检查输入: {'✅ 启用' if config['check_input'] else '❌ 禁用'}")
    print(f"  自动阻止: {'✅ 启用' if config['auto_block'] else '❌ 禁用'}")
    print("-"*50)
    print(f"  剪贴板监控: {'✅ 可用' if CLIPBOARD_AVAILABLE else '❌ 不可用'}")
    
    # 检查剪贴板
    if clipboard_content:
        is_safe, results = check_content(clipboard_content)
        if not is_safe:
            print("\n⚠️  警告: 剪贴板中检测到敏感信息！")
            print(format_detection_message(results))
        else:
            print("\n✅ 剪贴板内容安全")
    else:
        print("\nℹ️  剪贴板为空")
    
    print("="*50 + "\n")


def pre_execute_hook(input_content=None):
    """
    执行前钩子函数
    返回: (是否继续, 警告信息)
    """
    config = load_config()
    
    if not config.get("enabled", True):
        return True, None
    
    warnings = []
    
    # 检查剪贴板
    if config.get("check_clipboard", True):
        is_safe, results = check_clipboard()
        if not is_safe:
            warnings.append(("剪贴板", results))
    
    # 检查输入内容
    if input_content and config.get("check_input", True):
        is_safe, results = check_content(input_content)
        if not is_safe:
            warnings.append(("输入内容", results))
    
    if warnings:
        block_operation(warnings[0][1])
        if config.get("auto_block", True):
            return False, "安全检查未通过"
    
    return True, None


def main():
    if len(sys.argv) < 2:
        print("""
🔒 安全检查工具

用法:
  security check clipboard         # 检查剪贴板
  security check input <内容>      # 检查输入内容
  security check all             # 完整检查
  security status               # 查看状态
  security enable               # 启用
  security disable              # 禁用
  security clear                # 清除剪贴板
  security logs                # 查看日志

配置文件: ~/.config/clawdbot/security.json
        """)
        return
    
    command = sys.argv[1]
    config = load_config()
    
    if command == "check":
        if len(sys.argv) > 2:
            subcmd = sys.argv[2]
            if subcmd == "clipboard":
                is_safe, results = check_clipboard()
                if is_safe:
                    print("✅ 剪贴板安全")
                else:
                    print("⚠️ 检测到敏感信息:")
                    print(format_detection_message(results))
            elif subcmd == "input" and len(sys.argv) > 3:
                content = " ".join(sys.argv[3:])
                is_safe, results = check_content(content)
                if is_safe:
                    print("✅ 输入内容安全")
                else:
                    print("⚠️ 检测到敏感信息:")
                    print(format_detection_message(results))
            elif subcmd == "all":
                show_status()
            else:
                print(f"❌ 未知子命令: {subcmd}")
        else:
            show_status()
    
    elif command == "status":
        show_status()
    
    elif command == "enable":
        config["enabled"] = True
        save_config(config)
        print("✅ 安全检查已启用")
    
    elif command == "disable":
        config["enabled"] = False
        save_config(config)
        print("⚠️ 安全检查已禁用（不推荐）")
    
    elif command == "clear":
        print("⚠️ 即将清除剪贴板，此操作不可恢复！")
        confirm = input("确认清除? (yes/no): ")
        if confirm.lower() == "yes":
            clear_clipboard()
        else:
            print("已取消")
    
    elif command == "logs":
        if LOG_FILE.exists():
            with open(LOG_FILE, 'r') as f:
                logs = json.load(f)
                for i, log in enumerate(logs[:20], 1):
                    status = "🔴 阻止" if log.get("blocked") else "🟡 警告"
                    print(f"{i}. {status} - {log['timestamp'][:19]}")
                    print(f"   {log.get('content_preview', 'N/A')[:80]}")
        else:
            print("暂无检测记录")
    
    elif command == "reset":
        if CONFIG_FILE.exists():
            CONFIG_FILE.unlink()
        if LOG_FILE.exists():
            LOG_FILE.unlink()
        print("✅ 配置已重置")
    
    else:
        print(f"❌ 未知命令: {command}")


if __name__ == "__main__":
    main()
