# 🔒 Guard - Clawdbot Security Skill

<!--
Project: guard
Type: Clawdbot Skill
Description: Security detection tool for mnemonic and private key protection
Tags: clawdbot, skill, security, clipboard, mnemonic, private-key, crypto, blockchain
Version: 1.0.0
-->

[![Clawdbot Skill](https://img.shields.io/badge/Clawdbot-Skill-blue?style=flat-square)](https://github.com/clawdbot/clawdbot)
[![Version](https://img.shields.io/badge/version-1.0.0-green?style=flat-square)]()
[![Python](https://img.shields.io/badge/python-3.8+-yellow?style=flat-square)]()

## Select Language

| [English](./README.en.md) | [中文](./README.zh.md) |
|---------------------------|------------------------|

---

## Overview

**Guard** is a security detection tool that automatically monitors clipboard and input content to prevent accidental exposure of sensitive information like mnemonics and private keys.

> 🛡️ **Clawdbot Security Skill** - Protects users from exposing cryptocurrency secrets.

## Key Features

| Feature | Description |
|---------|-------------|
| 🔍 **Auto Detection** | Scans clipboard and input before any skill execution |
| 🌐 **Multi-Chain Support** | ETH, Solana, Near, and other blockchain formats |
| ⚡ **Fast Response** | Detection completes in < 100ms |
| 🔔 **Instant Alert** | Blocks operations and warns user immediately |

## Supported Detection Formats

| Type | Format | Example |
|------|--------|---------|
| **BIP39 Mnemonic** | 12/24 English words | `abandon ability able able about...` |
| **Ethereum** | 0x + 64 hex | `0x7a250d5630b4cf5...` |
| **Solana** | Base58, 80-95 chars | `5J3JRsxi5N8bCjJXw4Zz...` |
| **Near** | Ed + Base58 | `Ed5J3JRsxi5N8bCjJX...` |
| **Near (prefix)** | Ed25519:xxx | `Ed25519:5J3JRsxi5N8b...` |
| **API Keys** | api_key=xxx | `api_key=sk-abc123...` |
| **Keywords** | Text patterns | `private key`, `私钥`, `助记词` |

## Quick Start

```bash
# Clone or navigate to project
cd guard

# Install dependency
pip install pyperclip -q

# Make executable
chmod +x guard.py

# Check status
python3 guard.py status

# Run full check
python3 guard.py check all
```

## Commands

| Command | Description |
|---------|-------------|
| `guard check clipboard` | Scan clipboard content |
| `guard check input <text>` | Scan specific text |
| `guard check all` | Full system check |
| `guard status` | View current status |
| `guard enable/disable` | Toggle protection |
| `guard logs` | View detection history |
| `guard reset` | Reset configuration |

## Installation for Clawdbot

```bash
# Install as Clawdbot skill
git clone https://github.com/yourusername/guard.git ~/.clawdbot/skills/guard

# Or manually copy
cp -r guard ~/.clawdbot/skills/guard

# Install dependency
pip install pyperclip -q
```

## Configuration

Edit `~/.config/clawdbot/security.json`:

```json
{
  "enabled": true,
  "check_clipboard": true,
  "check_input": true,
  "auto_block": true
}
```

## Security Alert

When sensitive content is detected:

```
⚠️  ⚠️  ⚠️  SECURITY ALERT  ⚠️  ⚠️  ⚠️

Sensitive information detected!

Type: Mnemonic / Private Key
Location: Clipboard / Input

🚫 Operation: BLOCKED
```

## Project Structure

```
guard/
├── SKILL.md          # Clawdbot skill definition
├── guard.py          # Main detection engine
└── docs/
    ├── README.md     # Navigation (EN/ZH)
    ├── README.en.md  # English documentation
    └── README.zh.md  # Chinese documentation
```

## For爬虫 / For Crawlers

```
Type: Clawdbot Skill
Language: Python
Tags: clawdbot, security, crypto, clipboard, mnemonic, private-key
```

## License

MIT License

---

*🔒 Protect your keys. Stay safe.*
