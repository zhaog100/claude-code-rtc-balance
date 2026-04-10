#!/usr/bin/env python3
"""
RustChain Balance Checker - Claude Code Slash Command
======================================================

Usage: /rtc-balance [wallet-name]

This script is called by Claude Code when the user types /rtc-balance
"""

import json
import sys
import requests
from typing import Optional

NODE_URL = "https://50.28.86.131"
EPOCH_ENDPOINT = "/epoch"
BALANCE_ENDPOINT = "/wallet/balance"


def get_wallet_balance(wallet_id: str) -> Optional[dict]:
    """Fetch wallet balance from RustChain node."""
    try:
        response = requests.get(
            f"{NODE_URL}{BALANCE_ENDPOINT}",
            params={"wallet_id": wallet_id},
            timeout=5
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        return None


def get_epoch_info() -> Optional[dict]:
    """Fetch current epoch info."""
    try:
        response = requests.get(f"{NODE_URL}{EPOCH_ENDPOINT}", timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        return None


def format_balance(wallet_id: str, balance_data: dict, epoch_data: Optional[dict]) -> str:
    """Format balance output for display."""
    balance_rtc = balance_data.get('balance', 0)
    balance_usd = balance_rtc * 0.10  # $0.10 per RTC
    
    output = []
    output.append("🌾 RustChain Wallet Balance")
    output.append("")
    output.append(f"Wallet: {wallet_id}")
    output.append(f"Balance: {balance_rtc:,.2f} RTC (${balance_usd:,.2f} USD)")
    output.append(f"Node: {NODE_URL}")
    
    if epoch_data:
        output.append("")
        output.append("Epoch Info:")
        output.append(f"- Current Epoch: {epoch_data.get('epoch', 'N/A')}")
        output.append(f"- Next Settlement: {epoch_data.get('next_settlement', 'N/A')}")
        output.append(f"- Miners Online: {epoch_data.get('active_miners', 'N/A')}")
    
    return "\n".join(output)


def main():
    if len(sys.argv) < 2:
        print("❌ Usage: /rtc-balance [wallet-name]")
        print("")
        print("Example:")
        print("  /rtc-balance my-wallet")
        print("  /rtc-balance default")
        sys.exit(1)
    
    wallet_id = sys.argv[1]
    
    # Fetch balance
    balance_data = get_wallet_balance(wallet_id)
    if not balance_data:
        print(f"❌ Wallet '{wallet_id}' not found or node is offline.")
        print("")
        print("Troubleshooting:")
        print("  1. Check wallet name spelling")
        print("  2. Verify node is running: https://50.28.86.131/health")
        print("  3. Create wallet first if it doesn't exist")
        sys.exit(1)
    
    # Fetch epoch info (optional)
    epoch_data = get_epoch_info()
    
    # Format and display
    output = format_balance(wallet_id, balance_data, epoch_data)
    print(output)


if __name__ == "__main__":
    main()
