# FinTech Wallet & Ledger Engine

An object-oriented Python wallet and retail billing system built to handle bulk transactions with strict input validation and custom exception handling.

## Core Capabilities
- **OOP Architecture:** Clean class hierarchy with inheritance for wallet state and transaction processing.
- **Zero-Exploit Validation:** Blocks negative amounts, zero deposits, and invalid inputs using custom exceptions (`InvalidAmountError`, `TypingError`).
- **Automated Bulk Discounts:** Dynamically calculates tiered discounts (10%–20%) based on order quantity.
- **Smart Fund Recovery:** Interactive deposit loop to recover insufficient balances without losing transaction state.

## How to Run
```bash
python FinTech_Ledger_System.py
```
