import os
import json
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, asdict
from pathlib import Path
from getpass import getpass

# Constants
DATA_FILE = "bank_data.json"

@dataclass
class Account:
    name: str
    account_number: int
    age: int
    balance: float
    phone: str
    pin: str

class BankSystem:
    def __init__(self):
        self.accounts: Dict[int, Account] = self._load_data()
        self.next_account_number = 1111
        if self.accounts:
            self.next_account_number = max(self.accounts.keys()) + 1

    def _load_data(self) -> Dict[int, Account]:
        if not os.path.exists(DATA_FILE):
            return {}
        try:
            with open(DATA_FILE, 'r') as f:
                data = json.load(f)
                return {int(k): Account(**v) for k, v in data.items()}
        except (json.JSONDecodeError, FileNotFoundError):
            return {}

    def _save_data(self):
        with open(DATA_FILE, 'w') as f:
            json.dump({k: asdict(v) for k, v in self.accounts.items()}, f, indent=2)

    def add_account(self, name: str, age: int, initial_balance: float, phone: str, pin: str) -> Account:
        """Add a new account to the bank system."""
        if len(pin) != 4 or not pin.isdigit():
            raise ValueError("PIN must be 4 digits")
        if age < 18:
            raise ValueError("You must be at least 18 years old to open an account")
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative")
        if not phone.isdigit() or len(phone) != 10:
            raise ValueError("Phone number must be 10 digits")
            
        account = Account(
            name=name,
            account_number=self.next_account_number,
            age=age,
            balance=initial_balance,
            phone=phone,
            pin=pin
        )
        self.accounts[self.next_account_number] = account
        self.next_account_number += 1
        self._save_data()
        return account

    def get_account(self, account_number: int) -> Optional[Account]:
        """Retrieve an account by account number."""
        return self.accounts.get(account_number)

    def verify_pin(self, account_number: int, pin: str) -> bool:
        """Verify if the provided PIN matches the account's PIN."""
        account = self.get_account(account_number)
        return account is not None and account.pin == pin

    def withdraw(self, account_number: int, amount: float) -> Tuple[bool, str]:
        """Withdraw amount from the specified account."""
        account = self.get_account(account_number)
        if not account:
            return False, "Account not found"
        if amount <= 0:
            return False, "Amount must be positive"
        if amount > account.balance:
            return False, "Insufficient funds"
            
        account.balance -= amount
        self._save_data()
        return True, f"Successfully withdrew ${amount:.2f}. New balance: ${account.balance:.2f}"

    def deposit(self, account_number: int, amount: float) -> Tuple[bool, str]:
        """Deposit amount to the specified account."""
        account = self.get_account(account_number)
        if not account:
            return False, "Account not found"
        if amount <= 0:
            return False, "Amount must be positive"
            
        account.balance += amount
        self._save_data()
        return True, f"Successfully deposited ${amount:.2f}. New balance: ${account.balance:.2f}"

    def transfer(self, from_account_num: int, to_account_num: int, amount: float, pin: str) -> Tuple[bool, str]:
        """Transfer amount between two accounts."""
        if from_account_num == to_account_num:
            return False, "Cannot transfer to the same account"
            
        from_account = self.get_account(from_account_num)
        to_account = self.get_account(to_account_num)
        
        if not from_account or not to_account:
            return False, "One or both accounts not found"
            
        if not self.verify_pin(from_account_num, pin):
            return False, "Invalid PIN"
            
        if amount <= 0:
            return False, "Amount must be positive"
            
        if from_account.balance < amount:
            return False, "Insufficient funds"
            
        from_account.balance -= amount
        to_account.balance += amount
        self._save_data()
        
        return True, (
            f"Successfully transferred ${amount:.2f} to account {to_account_num}.\n"
            f"Your new balance: ${from_account.balance:.2f}"
        )

def clear_screen():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def get_input(prompt: str, input_type=str, validation=None):
    """Get and validate user input."""
    while True:
        try:
            value = input(prompt).strip()
            if not value and input_type != str:
                print("This field is required.")
                continue
                
            if input_type == int and not value.isdigit():
                print("Please enter a valid number.")
                continue
                
            value = input_type(value)
            
            if validation and not validation(value):
                continue
                
            return value
            
        except ValueError as e:
            print(f"Invalid input: {e}")

def validate_phone(phone: str) -> bool:
    """Validate phone number format."""
    if not phone.isdigit() or len(phone) != 10:
        print("Phone number must be 10 digits.")
        return False
    return True

def validate_pin(pin: str) -> bool:
    """Validate PIN format."""
    if len(pin) != 4 or not pin.isdigit():
        print("PIN must be exactly 4 digits.")
        return False
    return True

def show_account_details(account: Account):
    """Display account details."""
    print("\n=== Account Details ===")
    print(f"Account Number: {account.account_number}")
    print(f"Account Holder: {account.name}")
    print(f"Age: {account.age}")
    print(f"Phone: {account.phone}")
    print(f"Balance: ${account.balance:.2f}")
    print("=" * 30)

def main():
    """Main function to run the banking system."""
    bank = BankSystem()
    
    while True:
        clear_screen()
        print("\n===== BANKING SYSTEM =====")
        print("1. Add New Account")
        print("2. View Account Details")
        print("3. Withdraw Money")
        print("4. Deposit Money")
        print("5. Transfer Money")
        print("6. View All Accounts (Admin)")
        print("7. Exit")
        
        try:
            choice = int(input("\nEnter your choice (1-7): "))
        except ValueError:
            input("Invalid input. Please enter a number. Press Enter to continue...")
            continue

        if choice == 1:  # Add Account
            clear_screen()
            print("\n=== Add New Account ===")
            try:
                name = input("Enter your full name: ").strip()
                age = get_input("Enter your age: ", int, lambda x: x >= 18 or print("You must be at least 18 years old."))
                initial_balance = get_input("Enter initial balance: $", float, lambda x: x >= 0 or print("Balance cannot be negative."))
                phone = get_input("Enter your phone number (10 digits): ", str, validate_phone)
                pin = get_input("Create a 4-digit PIN: ", str, validate_pin)
                
                account = bank.add_account(name, age, initial_balance, phone, pin)
                print(f"\nAccount created successfully!")
                print(f"Account Number: {account.account_number}")
                print(f"Account Holder: {account.name}")
                print(f"Balance: ${account.balance:.2f}")
                
            except ValueError as e:
                print(f"Error: {str(e)}")
            
            input("\nPress Enter to continue...")
            
        elif choice == 2:  # View Account
            clear_screen()
            print("\n=== View Account Details ===")
            account_number = get_input("Enter account number: ", int)
            pin = getpass("Enter your PIN: ")
            
            account = bank.get_account(account_number)
            if not account:
                print("Account not found.")
            elif not bank.verify_pin(account_number, pin):
                print("Invalid PIN.")
            else:
                show_account_details(account)
                
            input("\nPress Enter to continue...")
            
        elif choice == 3:  # Withdraw
            clear_screen()
            print("\n=== Withdraw Money ===")
            account_number = get_input("Enter account number: ", int)
            pin = getpass("Enter your PIN: ")
            
            if not bank.verify_pin(account_number, pin):
                print("Invalid account number or PIN.")
            else:
                amount = get_input("Enter amount to withdraw: $", float, lambda x: x > 0 or print("Amount must be positive"))
                success, message = bank.withdraw(account_number, amount)
                print(message)
                
            input("\nPress Enter to continue...")
            
        elif choice == 4:  # Deposit
            clear_screen()
            print("\n=== Deposit Money ===")
            account_number = get_input("Enter account number: ", int)
            amount = get_input("Enter amount to deposit: $", float, lambda x: x > 0 or print("Amount must be positive"))
            
            success, message = bank.deposit(account_number, amount)
            print(message)
            
            input("\nPress Enter to continue...")
            
        elif choice == 5:  # Transfer
            clear_screen()
            print("\n=== Transfer Money ===")
            from_account = get_input("Enter your account number: ", int)
            to_account = get_input("Enter recipient's account number: ", int)
            pin = getpass("Enter your PIN: ")
            amount = get_input("Enter amount to transfer: $", float, lambda x: x > 0 or print("Amount must be positive"))
            
            success, message = bank.transfer(from_account, to_account, amount, pin)
            print(message)
            
            input("\nPress Enter to continue...")
            
        elif choice == 6:  # View All Accounts (Admin)
            clear_screen()
            print("\n=== All Accounts (Admin Only) ===")
            admin_pin = getpass("Enter admin PIN (hint: 1234): ")
            
            if admin_pin == "1234":  # Simple admin authentication
                accounts = bank.accounts.values()
                if not accounts:
                    print("No accounts found.")
                else:
                    for account in accounts:
                        show_account_details(account)
            else:
                print("Invalid admin PIN.")
                
            input("\nPress Enter to continue...")
            
        elif choice == 7:  # Exit
            print("\nThank you for using our banking system. Goodbye!")
            break
            
        else:
            input("Invalid choice. Please enter a number between 1-7. Press Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user. Exiting...")
    except Exception as e:
        print(f"\nAn error occurred: {str(e)}")
        print("Please contact support if the issue persists.")
