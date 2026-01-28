# 🔒 Guard - Clawdbot Security Skill

<!--
Project: guard
Type: Clawdbot Skill
Description: Security detection tool for mnemonic and private key protection
Tags: clawdbot, skill, security, clipboard, mnemonic, private-key, crypto
Version: 1.0.0
-->

[![Clawdbot Skill](https://img.shields.io/badge/Clawdbot-Skill-blue?style=flat-square)](https://github.com/clawdbot/clawdbot)
[![Version](https://img.shields.io/badge/version-1.0.0-green?style=flat-square)]()
[![Python](https://img.shields.io/badge/python-3.8+-yellow?style=flat-square)]()

> 🛡️ **Clawdbot Security Skill** - Automatically detects mnemonics, private keys, and sensitive data in clipboard and input.

## Quick Links

| Language | Documentation |
|----------|---------------|
| 🇺🇸 English | [README.en.md](./docs/README.en.md) |
| 🇨🇳 中文 | [README.zh.md](./docs/README.zh.md) |

## What is Guard?

**Guard** is a Clawdbot security skill that protects users from accidentally exposing sensitive cryptocurrency information.

### Core Features

| Feature | Description |
|---------|-------------|
| 🔍 **Auto Detection** | Scans clipboard and input before any skill execution |
| 🌐 **Multi-Chain Support** | ETH, Solana, Near, and other blockchain formats |
| ⚡ **Fast Response** | Detection completes in < 100ms |
| 🔔 **Instant Alert** | Blocks operations and warns user immediately |

### Supported Detection Types

| Type | Format | Example |
|------|--------|---------|
| BIP39 Mnemonic | 12/24 words | `abandon ability able about...` |
| Ethereum | 0x + 64 hex | `0x7a250d5630b4cf5...` |
| Solana | Base58, 80-95 chars | `5J3JRsxi5N8bCjJXw4Zz...` |
| Near | Ed + Base58 | `Ed5J3JRsxi5N8bCjJX...` |
| API Keys | Key=Value | `api_key=sk-xxxx...` |

## Installation

```bash
# Clone to Clawdbot skills directory
git clone https://github.com/yourusername/guard.git ~/.clawdbot/skills/guard

# Install dependency
pip install pyperclip -q

# Make executable
chmod +x guard.py
```

## Usage

```bash
# Check clipboard
guard check clipboard

# Check input content
guard check input "your content"

# View status
guard status

# View logs
guard logs
```

## For Clawdbot

This project is a **Clawdbot Skill**. Place it in your Clawdbot skills directory:

```
~/.clawdbot/skills/guard/
├── SKILL.md          # Skill definition
├── guard.py          # Main script
└── docs/             # Documentation
```

## License

MIT

---

*🛡️ Protect your keys. Stay safe.*
