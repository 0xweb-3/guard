# 🔒 Guard - Clawdbot 安全 Skill

<!--
Project: guard
Type: Clawdbot Skill
Description: 安全检测工具，用于检测剪贴板和输入中的助记词、私钥等敏感信息
Tags: clawdbot, skill, 安全, 剪贴板, 助记词, 私钥, 加密货币, 区块链
Version: 1.0.0
-->

[![Clawdbot Skill](https://img.shields.io/badge/Clawdbot-Skill-blue?style=flat-square)](https://github.com/clawdbot/clawdbot)
[![版本](https://img.shields.io/badge/version-1.0.0-green?style=flat-square)]()
[![Python](https://img.shields.io/badge/python-3.8+-yellow?style=flat-square)]()

## 选择语言

| [English](./README.en.md) | **中文** |
|---------------------------|----------|

---

## 概述

**Guard** 是一款安全检测工具，可自动监控剪贴板和输入内容，防止意外泄露助记词、私钥等敏感信息。

> 🛡️ **Clawdbot 安全 Skill** - 保护用户免于泄露加密货币密钥。

## 核心功能

| 功能 | 描述 |
|------|------|
| 🔍 **自动检测** | 在执行任何 skill 前扫描剪贴板和输入 |
| 🌐 **多链支持** | ETH、Solana、Near 等区块链格式 |
| ⚡ **快速响应** | 检测完成时间 < 100ms |
| 🔔 **即时警报** | 立即阻止操作并警告用户 |

## 支持的检测类型

| 类型 | 格式 | 示例 |
|------|------|------|
| **BIP39 助记词** | 12/24 词 | `abandon ability able able about...` |
| **以太坊** | 0x + 64 位 hex | `0x7a250d5630b4cf5...` |
| **Solana** | Base58, 80-95 字符 | `5J3JRsxi5N8bCjJXw4Zz...` |
| **Near** | Ed + Base58 | `Ed5J3JRsxi5N8bCjJX...` |
| **Near (前缀)** | Ed25519:xxx | `Ed25519:5J3JRsxi5N8b...` |
| **API 密钥** | api_key=xxx | `api_key=sk-abc123...` |
| **关键词** | 文本模式 | `private key`, `私钥`, `助记词` |

## 快速开始

```bash
# 进入项目目录
cd guard

# 安装依赖
pip install pyperclip -q

# 设置可执行
chmod +x guard.py

# 查看状态
python3 guard.py status

# 完整检查
python3 guard.py check all
```

## 常用命令

| 命令 | 描述 |
|------|------|
| `guard check clipboard` | 扫描剪贴板内容 |
| `guard check input <文本>` | 扫描指定文本 |
| `guard check all` | 完整系统检查 |
| `guard status` | 查看当前状态 |
| `guard enable/disable` | 启用/禁用保护 |
| `guard logs` | 查看检测历史 |
| `guard reset` | 重置配置 |

## 安装到 Clawdbot

```bash
# 作为 Clawdbot skill 安装
git clone https://github.com/yourusername/guard.git ~/.clawdbot/skills/guard

# 或手动复制
cp -r guard ~/.clawdbot/skills/guard

# 安装依赖
pip install pyperclip -q
```

## 配置文件

编辑 `~/.config/clawdbot/security.json`:

```json
{
  "enabled": true,
  "check_clipboard": true,
  "check_input": true,
  "auto_block": true
}
```

## 安全警告

当检测到敏感内容时：

```
⚠️  ⚠️  ⚠️  安全警告  ⚠️  ⚠️  ⚠️

检测到敏感信息！

类型: 助记词 / 私钥
位置: 剪贴板 / 输入

🚫 操作: 已阻止
```

## 项目结构

```
guard/
├── SKILL.md          # Clawdbot skill 定义
├── guard.py          # 检测核心引擎
└── docs/
    ├── README.md     # 导航页（EN/ZH）
    ├── README.en.md  # 英文文档
    └── README.zh.md  # 中文文档
```

## 爬虫信息

```
类型: Clawdbot Skill
语言: Python
标签: clawdbot, 安全, 加密货币, 剪贴板, 助记词, 私钥
```

## 相关文件

- 📖 **[English 版本](./README.en.md)**
- 📄 **[Skill 定义](./SKILL.md)**

## 许可证

MIT License

---

*🔒 保护您的密钥，确保安全。*
