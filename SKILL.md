---
name: guard
description: Security check tool that detects mnemonics, private keys, and sensitive information in clipboard and input before executing any skill operations.
metadata: {"clawdbot":{"emoji":"🔒","requires":{"bins":["python3"]},"install":[{"id":"pip","kind":"pip","packages":["pyperclip"],"label":"Install dependency (pip install pyperclip)"}]}}
---

# guard 🔒

Security Check Tool - Mnemonic & Private Key Detection

## Features

### Automatic Detection (Pre-Execute Hook)

1. **Clipboard Detection**
   - Automatically reads system clipboard
   - Detects mnemonics (12/24-word BIP39 phrases)
   - Detects private keys (ETH, Solana, Near, etc.)

2. **Input Content Detection**
   - Scans user prompts for sensitive data
   - Detects keywords in file paths
   - Blocks sensitive info from leaking

### Supported Detection Formats

| Chain/Type | Format | Example |
|------------|--------|---------|
| **BIP39 Mnemonic** | 12/24 English words | `abandon ability able able about...` |
| **Ethereum** | 0x + 64 hex | `0x7a250d5630b4cf5...` |
| **Solana** | Base58, 80-95 chars | `5J3JRsxi5N8bCjJXw4Zz...` |
| **Near** | Ed + Base58 | `Ed5J3JRsxi5N8bCjJX...` |
| **Near (prefix)** | Ed25519:xxx | `Ed25519:5J3JRsxi5N8b...` |
| **API Keys** | api_key=xxx | `api_key=sk-abc123...` |
| **Keywords** | Text patterns | `private key`, `私钥`, `助记词` |

## Usage

### Automatic Protection

All skills trigger security check before execution. No manual action needed.

### Manual Commands

```bash
# Check clipboard
security check clipboard

# Check input content
security check input "your content here"

# Full status check
security check all

# Enable/disable
security enable
security disable

# View current status
security status

# View detection logs
security logs

# Reset configuration
security reset
```

## Configuration

Location: `~/.config/clawdbot/security.json`

```json
{
  "enabled": true,
  "check_clipboard": true,
  "check_input": true,
  "auto_block": true,
  "notifications": {
    "console": true,
    "sound": false
  },
  "whitelist": [],
  "blocked_keywords": [
    "mnemonic",
    "private key",
    "私钥",
    "助记词",
    "seed phrase"
  ]
}
```

## Response

When sensitive content is detected:

```
⚠️  ⚠️  ⚠️  SECURITY ALERT  ⚠️  ⚠️  ⚠️

Sensitive information detected!

Type: Mnemonic / Private Key / Keyword
Location: Clipboard / Input

Actions:
1. ✅ Clear clipboard immediately
2. ✅ Don't copy sensitive data
3. ✅ Refresh clipboard after use

🚫 Current operation: BLOCKED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## Installation

```bash
# Install dependency
pip install pyperclip -q

# Make executable
chmod +x guard.py

# Test installation
python3 guard.py status
```

## Troubleshooting

```bash
# Check status
security status

# View detailed logs
security logs

# Reset config
security reset

# Reinstall dependency
pip install pyperclip -q
```

## Security Best Practices

### ✅ Do

- Store mnemonics offline
- Use hardware wallets
- Clear clipboard after use
- Keep multiple backups

### ❌ Don't

- Paste into online documents
- Share via chat apps
- Store in cloud sync
- Take screenshots of keys
