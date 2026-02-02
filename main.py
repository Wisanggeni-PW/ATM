balance = 0

def deposit(amount):
    global balance
    balance += amount
    print(f"\n✓ Successfully deposited Rp.{amount:,}")
    print(f"New balance: Rp.{balance:,}\n")

def withdraw(amount):
    global balance
    if amount > balance:
        print(f"\n✗ Insufficient balance!")
        print(f"Available: Rp.{balance:,}\n")
        return False
    balance -= amount
    print(f"\n✓ Successfully withdrew Rp.{amount:,}")
    print(f"New balance: Rp.{balance:,}\n")
    return True

def current_balance():
    print(f"\n{'='*40}")
    print(f"Current Balance: Rp.{balance:,}")
    print(f"{'='*40}\n")

def display_menu():
    print("\n" + "="*40)
    print("The National Bank of North Java")
    print("="*40)
    print(f"Current Balance: Rp.{balance:,}")
    print("-"*40)
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")
    print("="*40)

while True:
    display_menu()
    user_input = input("Select an option (1-4): ").strip()
    
    if user_input == '1':
        try:
            amount = int(input("Enter amount to deposit: Rp."))
            if amount <= 0:
                print("\n✗ Amount must be greater than 0!\n")
            else:
                deposit(amount)
        except ValueError:
            print("\n✗ Invalid input! Please enter a valid number.\n")
    
    elif user_input == '2':
        try:
            amount = int(input("Enter amount to withdraw: Rp."))
            if amount <= 0:
                print("\n✗ Amount must be greater than 0!\n")
            else:
                withdraw(amount)
        except ValueError:
            print("\n✗ Invalid input! Please enter a valid number.\n")
    
    elif user_input == '3':
        current_balance()
    
    elif user_input == '4':
        print("\nThank you for using National Bank of North Java!")
        print("Goodbye!\n")
        break
    
    else:
        print("\n✗ Invalid option! Please select 1-4.\n")