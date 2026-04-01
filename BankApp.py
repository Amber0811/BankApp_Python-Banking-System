# BankApp.py
# Final Project: Bank Application
# Author: Sandi Shwe Win
# Date: [Your Submission Date]

# Description:
# This program simulates a banking system using data from UserInformation.txt.
# It allows users to login, deposit, withdraw, check balances, change user, and add new clients.
# Usernames and passwords are case-sensitive. The program validates inputs and updates the file on exit.

import os

# Global lists
usernames = []
passwords = []
balances = []

# Load data from file
def load_data():
    if not os.path.exists("UserInformation.txt"):
        print("UserInformation.txt not found. Creating a new file.")
        open("UserInformation.txt", "w").close()
    with open("UserInformation.txt", "r") as file:
        for line in file:
            parts = line.strip().split()
            if len(parts) == 3:
                username = parts[0]
                password = parts[1]
                try:
                    balance = float(parts[2])
                except ValueError:
                    balance = 0.0
                usernames.append(username)
                passwords.append(password)
                balances.append(balance)

# Save data to file
def save_data():
    with open("UserInformation.txt", "w") as file:
        for i in range(len(usernames)):
            file.write(f"{usernames[i]} {passwords[i]} {balances[i]:.2f}\n")

# Show balance
def show_balance(index):
    print(f"\n[Balance] {usernames[index]}: ${balances[index]:.2f}")

# Deposit money
def deposit(index):
    try:
        amount = float(input("Enter the amount to deposit: $"))
        if amount > 0:
            balances[index] += amount
            print(f"✅ ${amount:.2f} deposited.")
            show_balance(index)
        else:
            print("❌ Invalid amount. Enter a positive number.")
    except ValueError:
        print("❌ Invalid input. Please enter a number.")

# Withdraw money
def withdraw(index):
    show_balance(index)
    try:
        amount = float(input("Enter the amount to withdraw: $"))
        if amount > 0:
            if amount <= balances[index]:
                balances[index] -= amount
                print(f"✅ ${amount:.2f} withdrawn.")
                show_balance(index)
            else:
                print("❌ Insufficient funds.")
        else:
            print("❌ Invalid amount. Enter a positive number.")
    except ValueError:
        print("❌ Invalid input. Please enter a number.")

# Change user
def change_user():
    return login()

# Add new user
def add_new_user():
    username = input("Enter new username: ").strip()
    if username in usernames:
        print("❌ Username already exists.")
        return
    password = input("Enter new password: ").strip()
    try:
        balance = float(input("Enter starting balance: $"))
        if balance < 0:
            print("❌ Balance cannot be negative.")
            return
        usernames.append(username)
        passwords.append(password)
        balances.append(balance)
        print(f"✅ New user '{username}' added.")
    except ValueError:
        print("❌ Invalid balance. Please enter a number.")

# Login function
def login():
    while True:
        username = input("Username: ").strip()
        password = input("Password: ").strip()
        if username in usernames:
            index = usernames.index(username)
            if password == passwords[index]:
                print(f"✅ Login successful. Welcome, {username}!")
                return index
            else:
                print("❌ Incorrect password.")
        else:
            print("❌ Username not found.")

# Main program
def main():
    load_data()
    print("💻 Welcome to BankApp!")
    user_index = login()

    while True:
        print("\n--- BankApp Menu ---")
        print("D - Deposit Money")
        print("W - Withdraw Money")
        print("B - Display Balance")
        print("C - Change User")
        print("A - Add New Client")
        print("E - Exit Program")
        choice = input("Enter your choice: ").strip().upper()

        if choice == 'D':
            deposit(user_index)
        elif choice == 'W':
            withdraw(user_index)
        elif choice == 'B':
            show_balance(user_index)
        elif choice == 'C':
            user_index = change_user()
        elif choice == 'A':
            add_new_user()
        elif choice == 'E':
            save_data()
            print("✅ Data saved. Exiting BankApp. Thank you for using our service!")
            break
        else:
            print("❌ Invalid option. Please try again.")

if __name__ == "__main__":
    main()
