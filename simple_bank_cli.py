#!/usr/bin/env python3
import os

# ---------- Config / Auth ----------
DEFAULT_USERNAME = os.getenv("APP_USERNAME", "Ali")
DEFAULT_PIN = int(os.getenv("APP_PIN", "1111"))  

LOCALE = os.getenv("LOCALE", "en").lower()  # "en" or "fa"

STRINGS = {
    "en": {
        "welcome": "Welcome",
        "initial_menu": "1) Login\n2) Exit",
        "choice_prompt": "Enter your choice (1/2): ",
        "username_prompt": "Enter username (first letter must be capital): ",
        "pin_prompt": "Enter PIN: ",
        "login_failed": "Login failed. Invalid username or PIN.",
        "main_menu": (
            "1) Open Account\n"
            "2) Check Balance\n"
            "3) Make Deposit\n"
            "4) Withdraw Funds\n"
            "5) Logout"
        ),
        "main_choice_prompt": "Enter your choice (1/2/3/4/5): ",
        "select_type": "Select account type:\n1) Checking\n2) Savings",
        "type_prompt": "Enter account type (1/2): ",
        "checking_open": "Checking account opened successfully. Initial balance: {balance}",
        "savings_open": "Savings account opened successfully. Initial balance: {balance}",
        "invalid_choice": "Invalid choice. Please try again.",
        "not_opened": "Error: You have not opened an account yet.",
        "account_details": "--- Account Details ---\nAccount Type: {typ}\nCurrent Balance: {bal}",
        "deposit_prompt": "Enter amount to deposit: ",
        "deposit_positive": "Error: Deposit amount must be positive.",
        "deposit_success": "Deposit successful. New balance: {bal}",
        "withdraw_prompt": "Enter amount to withdraw: ",
        "withdraw_positive": "Error: Withdrawal amount must be positive.",
        "withdraw_insufficient": "Error: Insufficient funds. Your balance is {bal}.",
        "withdraw_success": "Withdrawal successful. New balance: {bal}",
        "logout": "Logging out. Returning to main menu.",
        "goodbye": "Exiting program. Goodbye!",
        "checking": "Checking",
        "savings": "Savings",
        "unknown": "Unknown",
        "int_required": "Error: Please enter a positive integer.",
        "pin_int": "Error: PIN must be an integer.",
        "first_screen": "="*30,
        "second_screen": "-"*30,
    },
    "fa": {
        "welcome": "خوش آمدید",
        "initial_menu": "1) ورود\n2) خروج",
        "choice_prompt": "انتخاب (1/2): ",
        "username_prompt": "نام کاربری (حرف اول بزرگ): ",
        "pin_prompt": "PIN را وارد کنید: ",
        "login_failed": "ورود ناموفق. نام کاربری یا PIN اشتباه است.",
        "main_menu": (
            "1) باز کردن حساب\n"
            "2) بررسی موجودی\n"
            "3) واریز\n"
            "4) برداشت\n"
            "5) خروج از حساب"
        ),
        "main_choice_prompt": "انتخاب (1/2/3/4/5): ",
        "select_type": "نوع حساب را انتخاب کنید:\n1) جاری (Checking)\n2) پس‌انداز (Savings)",
        "type_prompt": "نوع حساب (1/2): ",
        "checking_open": "حساب جاری باز شد. موجودی اولیه: {balance}",
        "savings_open": "حساب پس‌انداز باز شد. موجودی اولیه: {balance}",
        "invalid_choice": "انتخاب نامعتبر. دوباره تلاش کنید.",
        "not_opened": "خطا: هنوز حسابی باز نکرده‌اید.",
        "account_details": "--- اطلاعات حساب ---\nنوع حساب: {typ}\nموجودی فعلی: {bal}",
        "deposit_prompt": "مبلغ واریزی: ",
        "deposit_positive": "خطا: مبلغ واریز باید مثبت باشد.",
        "deposit_success": "واریز موفق. موجودی جدید: {bal}",
        "withdraw_prompt": "مبلغ برداشت: ",
        "withdraw_positive": "خطا: مبلغ برداشت باید مثبت باشد.",
        "withdraw_insufficient": "خطا: موجودی کافی نیست. موجودی شما: {bal}",
        "withdraw_success": "برداشت موفق. موجودی جدید: {bal}",
        "logout": "خروج از حساب. بازگشت به منوی اصلی.",
        "goodbye": "خروج از برنامه. بدرود!",
        "checking": "جاری (Checking)",
        "savings": "پس‌انداز (Savings)",
        "unknown": "نامشخص",
        "int_required": "خطا: لطفا یک عدد صحیح مثبت وارد کنید.",
        "pin_int": "خطا: PIN باید عدد صحیح باشد.",
        "first_screen": "="*30,
        "second_screen": "-"*30,
    },
}

S = STRINGS["fa" if LOCALE == "fa" else "en"]

class BankApp:
    def __init__(self):
        self.username = None
        self.authenticated = False
        self.account_type = None  # 1 checking, 2 savings
        self.balance = None

    def show_initial_menu(self):
        print("\n" + S["first_screen"])
        print(S["initial_menu"])
        print(S["first_screen"])
        return input(S["choice_prompt"])

    def login(self):
        try:
            username = input(S["username_prompt"]).strip()
            pin_str = input(S["pin_prompt"]).strip()
            pin = int(pin_str)

            if username == DEFAULT_USERNAME and pin == DEFAULT_PIN:
                self.username = username
                self.authenticated = True
                print(f"\n{S['welcome']} {self.username}")
                return True
            else:
                print(S["login_failed"])
                return False
        except ValueError:
            print(S["pin_int"])
            return False

    def show_main_menu(self):
        print("\n" + S["second_screen"])
        print(S["main_menu"])
        print(S["second_screen"])
        return input(S["main_choice_prompt"])

    def open_account(self):
        while True:
            print("\n" + S["select_type"])
            choice = input(S["type_prompt"]).strip()
            if choice == "1":
                self.account_type = 1
                self.balance = 2000
                print(S["checking_open"].format(balance=self.balance))
                return
            elif choice == "2":
                self.account_type = 2
                self.balance = 5000
                print(S["savings_open"].format(balance=self.balance))
                return
            else:
                print(S["invalid_choice"])

    def check_balance(self):
        if self.balance is None or self.account_type is None:
            print("\n" + S["not_opened"])
            return
        typ = S["checking"] if self.account_type == 1 else S["savings"] if self.account_type == 2 else S["unknown"]
        print("\n" + S["account_details"].format(typ=typ, bal=self.balance))

    def make_deposit(self):
        if self.balance is None:
            print("\n" + S["not_opened"])
            return
        while True:
            try:
                amount = int(input(S["deposit_prompt"]).strip())
                if amount > 0:
                    self.balance += amount
                    print(S["deposit_success"].format(bal=self.balance))
                    return
                else:
                    print(S["deposit_positive"])
            except ValueError:
                print(S["int_required"])

    def withdraw(self):
        if self.balance is None:
            print("\n" + S["not_opened"])
            return
        while True:
            try:
                amount = int(input(S["withdraw_prompt"]).strip())
                if amount <= 0:
                    print(S["withdraw_positive"])
                elif amount > self.balance:
                    print(S["withdraw_insufficient"].format(bal=self.balance))
                else:
                    self.balance -= amount
                    print(S["withdraw_success"].format(bal=self.balance))
                    return
            except ValueError:
                print(S["int_required"])

    def run(self):
        while True:
            choice = self.show_initial_menu()
            if choice == "1":
                if self.login():
                    while True:
                        m = self.show_main_menu()
                        if m == "1":
                            self.open_account()
                        elif m == "2":
                            self.check_balance()
                        elif m == "3":
                            self.make_deposit()
                        elif m == "4":
                            self.withdraw()
                        elif m == "5":
                            print("\n" + S["logout"])
                            break
                        else:
                            print(S["invalid_choice"])
            elif choice == "2":
                print(S["goodbye"])
                break
            else:
                print(S["invalid_choice"])


if __name__ == "__main__":
    BankApp().run()
