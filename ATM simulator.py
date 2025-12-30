#Class which contains balance,deposit,withdraw and exit

class Bank:
    def __init__(self,balance=1000):
      self.balance = balance

    def check_balance(self):
        print(f"The balance is: {self.balance}")
    def passwd(pin_code):
        MAX_TRIES = 3
        for attempt in range(MAX_TRIES):
            entered_pin = input("Enter your 4-digit PIN: ")
            if entered_pin == pin_code:
                print("Authentication successful!\n")
            return True
        else:
                print(f"Incorrect PIN. {MAX_TRIES - attempt - 1} tries left.")
                return False

    def deposit(self):
        amount1 = int(input("Enter Amount to deposit:"))
        print(amount1)
        self.balance = self.balance + amount1
        print("The deposit is successful")
    
    def withdraw(self):
        amount2 = int(input("Enter Amount to withdraw:"))

        if amount2 >= self.balance:
         print("insufficient funds")
        elif amount2 < self.balance:
         withdraw = self.balance - amount2
         print(f"Your balance is {withdraw}")

    def run(self):
        while True:
            print("\n WELCOME TO ATM SIMULATOR")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Exit")
            choice = input("Choose an option (1-4): ")
            if choice == '1':
                self.check_balance()
            elif choice == '2':
                self.deposit()
            elif choice == '3':
                self.withdraw()
            elif choice == '4':
                        print("Thank you for using the ATM. Goodbye!")
                        break
            else:
                        print("Invalid choice. Please try again.")

ATM = Bank()
ATM.run()


    


