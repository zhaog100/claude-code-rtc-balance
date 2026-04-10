# /rtc-balance - Claude Code Slash Command

**Usage**: `/rtc-balance [wallet-name]`

**Description**: Check RustChain wallet balance without leaving the terminal.

## Examples

```
/rtc-balance my-wallet
/rtc-balance default
/rtc-balance agent-wallet-123
```

## Output Format

```
🌾 RustChain Wallet Balance

Wallet: my-wallet
Balance: 1,234.56 RTC ($123.46 USD)
Node: https://50.28.86.131

Epoch Info:
- Current Epoch: 42
- Next Settlement: 14:32:45
- Miners Online: 12
```

## Error Handling

- **Wallet not found**: "Wallet 'xxx' not found. Create it first on the node."
- **Node offline**: "RustChain node is offline. Try again later."
- **Invalid format**: "Usage: /rtc-balance [wallet-name]"
