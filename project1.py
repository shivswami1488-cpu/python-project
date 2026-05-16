import tkinter as tk
from tkinter import messagebox, simpledialog
from datetime import datetime

account_file = "account.txt"
history_file = "history.txt"

def create_account_file():
    try:
        file = open(account_file, "r")
        file.close()
    except FileNotFoundError:
        file = open(account_file, "w")
        file.write("1234567890\n")
        file.write("1234\n")
        file.write("5000\n")
        file.close()

def create_history_file():
    try:
        file = open(history_file, "r")
        file.close()
    except FileNotFoundError:
        file = open(history_file, "w")
        file.write("Transaction History\n")
        file.close()

def read_data():
    file = open(account_file, "r")
    data = file.readlines()
    file.close()

    card = data[0].strip()
    pin = data[1].strip()
    balance = float(data[2].strip())
    return card, pin, balance

def write_data(card, pin, balance):
    file = open(account_file, "w")
    file.write(card + "\n")
    file.write(pin + "\n")
    file.write(str(balance) + "\n")
    file.close()

def add_history(text):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file = open(history_file, "a")
    file.write(now + " - " + text + "\n")
    file.close()

def login():
    entered_card = entry_card.get()
    entered_pin = entry_pin.get()

    card, pin, balance = read_data()

    if entered_card == card and entered_pin == pin:
        add_history("Login successful")
        login_frame.pack_forget()
        menu_frame.pack()
    else:
        add_history("Login failed")
        messagebox.showerror("Error", "Invalid Card Number or PIN")

def check_balance():
    card, pin, balance = read_data()
    add_history("Balance checked - Balance: Rs " + str(balance))
    messagebox.showinfo("Balance", "Your balance is Rs " + str(balance))

def deposit():
    card, pin, balance = read_data()
    amount = simpledialog.askfloat("Deposit", "Enter amount to deposit:")

    if amount is not None:
        if amount > 0:
            balance = balance + amount
            write_data(card, pin, balance)
            add_history("Deposit - Rs " + str(amount) + " - Balance: Rs " + str(balance))
            messagebox.showinfo("Success", "Amount deposited successfully")
        else:
            add_history("Invalid deposit amount")
            messagebox.showerror("Error", "Invalid amount")

def withdraw():
    card, pin, balance = read_data()
    amount = simpledialog.askfloat("Withdraw", "Enter amount to withdraw:")

    if amount is not None:
        if amount <= 0:
            add_history("Invalid withdrawal amount")
            messagebox.showerror("Error", "Invalid amount")
        elif amount > balance:
            add_history("Withdraw failed - Rs " + str(amount) + " - Insufficient balance")
            messagebox.showerror("Error", "Insufficient balance")
        else:
            balance = balance - amount
            write_data(card, pin, balance)
            add_history("Withdraw - Rs " + str(amount) + " - Balance: Rs " + str(balance))
            messagebox.showinfo("Success", "Please collect your cash")

def change_pin():
    card, pin, balance = read_data()
    new_pin = simpledialog.askstring("Change PIN", "Enter new 4-digit PIN:")

    if new_pin is not None:
        if len(new_pin) == 4 and new_pin.isdigit():
            write_data(card, new_pin, balance)
            add_history("PIN changed successfully")
            messagebox.showinfo("Success", "PIN changed successfully")
        else:
            add_history("Invalid PIN change attempt")
            messagebox.showerror("Error", "PIN must be 4 digits")

def show_history():
    file = open(history_file, "r")
    data = file.read()
    file.close()
    messagebox.showinfo("Transaction History", data)

def exit_app():
    root.destroy()

create_account_file()
create_history_file()

root = tk.Tk()
root.title("ATM Simulator")
root.geometry("400x400")

login_frame = tk.Frame(root)
login_frame.pack(pady=30)

tk.Label(login_frame, text="ATM Login").pack(pady=10)

tk.Label(login_frame, text="Card Number").pack()
entry_card = tk.Entry(login_frame)
entry_card.pack(pady=5)

tk.Label(login_frame, text="PIN").pack()
entry_pin = tk.Entry(login_frame, show="*")
entry_pin.pack(pady=5)

tk.Button(login_frame, text="Login", command=login).pack(pady=10)

menu_frame = tk.Frame(root)

tk.Label(menu_frame, text="ATM Menu").pack(pady=10)
tk.Button(menu_frame, text="Check Balance", width=20, command=check_balance).pack(pady=5)
tk.Button(menu_frame, text="Deposit", width=20, command=deposit).pack(pady=5)
tk.Button(menu_frame, text="Withdraw", width=20, command=withdraw).pack(pady=5)
tk.Button(menu_frame, text="Change PIN", width=20, command=change_pin).pack(pady=5)
tk.Button(menu_frame, text="View History", width=20, command=show_history).pack(pady=5)
tk.Button(menu_frame, text="Exit", width=20, command=exit_app).pack(pady=5)

root.mainloop()