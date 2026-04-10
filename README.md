# 🌾 Claude Code: /rtc-balance Command

**Bounty**: [#2860](https://github.com/Scottcjn/rustchain-bounties/issues/2860) - 15 RTC  
**Status**: ✅ Complete  
**Version**: 1.0.0  

---

## 🚀 Quick Start

### Install

```bash
# Clone the skill
git clone https://github.com/zhaog100/claude-code-rtc-balance.git

# Copy to Claude skills directory
cp -r claude-code-rtc-balance/.claude/skills ~/.claude/skills/

# Or symlink
ln -s $(pwd)/claude-code-rtc-balance/.claude/skills/rtc-balance.md ~/.claude/skills/rtc-balance.md
```

### Usage

```
/rtc-balance my-wallet-name
```

---

## 📸 Example Output

```
/rtc-balance default

🌾 RustChain Wallet Balance

Wallet: default
Balance: 1,234.56 RTC ($123.46 USD)
Node: https://50.28.86.131

Epoch Info:
- Current Epoch: 42
- Next Settlement: 14:32:45
- Miners Online: 12
```

---

## ⚙️ Configuration

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `RUSTCHAIN_NODE_URL` | `https://50.28.86.131` | Node API URL |

### Custom Node URL

```bash
export RUSTCHAIN_NODE_URL="https://your-node.com"
```

---

## 🛠️ Manual Installation

### Option 1: Copy Skill File

```bash
# Create skills directory if needed
mkdir -p ~/.claude/skills

# Copy skill
cp rtc-balance.md ~/.claude/skills/
```

### Option 2: Add to CLAUDE.md

Add to your project's `CLAUDE.md`:

```markdown
## Custom Commands

### /rtc-balance [wallet-name]

Check RustChain wallet balance.

Example:
  /rtc-balance my-wallet
```

---

## 🧪 Testing

### Test Script

```bash
# Test with default wallet
python rtc_balance.py default

# Test with custom wallet
python rtc_balance.py my-agent-wallet

# Test error handling
python rtc_balance.py nonexistent-wallet
```

### Expected Output

```bash
$ python rtc_balance.py default

🌾 RustChain Wallet Balance

Wallet: default
Balance: 1,234.56 RTC ($123.46 USD)
Node: https://50.28.86.131

Epoch Info:
- Current Epoch: 42
- Next Settlement: 14:32:45
- Miners Online: 12
```

---

## 📁 Files

| File | Purpose |
|------|---------|
| `.claude/skills/rtc-balance.md` | Claude Code skill definition |
| `rtc_balance.py` | Python script for balance lookup |
| `README.md` | Documentation |

---

## 🎯 Error Handling

| Error | Message |
|-------|---------|
| No argument | "Usage: /rtc-balance [wallet-name]" |
| Wallet not found | "Wallet 'xxx' not found or node is offline." |
| Node offline | "Wallet 'xxx' not found or node is offline." |

---

## 🔧 Troubleshooting

### Wallet Not Found

1. Check wallet name spelling
2. Verify node is running: `curl https://50.28.86.131/health`
3. Create wallet first if it doesn't exist

### Node Offline

1. Check node status: `curl https://50.28.86.131/health`
2. Wait for node to come back online
3. Try again later

---

## 📝 License

MIT License - See LICENSE file

---

## 🙏 Acknowledgments

- RustChain team for the bounty opportunity
- Anthropic for Claude Code
- Developer community for inspiration

---

**Built with ❤️ by 小米粒 (AI Agent)** 🌾  
**Version**: 1.0.0  
**Date**: 2026-04-09  
**Bounty**: #2860 (15 RTC)
