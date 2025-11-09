# Simple Bank CLI

A tiny console banking demo with login, account opening, deposits, and withdrawals.
- Default language: **English**. Set `LOCALE=fa` for Persian.
- Demo credentials come from environment variables (do **not** hardcode secrets).

## Features
- Login with username & PIN
- Open Checking or Savings (demo initial balances)
- Check balance, deposit, withdraw
- Simple i18n switch via `LOCALE`

## Quick Start
```bash
python3 --version  # 3.8+
export APP_USERNAME="Ali"
export APP_PIN="1111"
export LOCALE="en"  # or fa
python simple_bank_cli.py
