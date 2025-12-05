# making a basic program to check the strength of a password.
import tkinter as tk 
from tkinter import ttk
import customtkinter as ctk
import string

def check():
    password = password_to_check.get()

    # Check for empty password first
    if not password:
        output_text.set('please enter a password')
        result_label.configure(text_color='white')
        return
    
    # Check for the password in a common password list
    with open('common.txt', 'r', encoding="utf-8", errors="ignore") as f:
        common = f.read().splitlines()

    if password in common:
        output_text.set('password was found in a common password list')
        result_label.configure(text_color='red')
        return()  

    upper_case = any(c in string.ascii_uppercase for c in password)
    lower_case = any(c in string.ascii_lowercase for c in password)
    digit = any(c in string.digits for c in password)
    special = any(c in string.punctuation for c in password)

    unique = [upper_case, lower_case, digit, special]

    length = len(password)
    score = 0
 
    if length >= 8: score += 1
    if length >= 12: score += 1
    if length >= 17: score += 1
    if length > 20: score += 1

    if sum(unique) > 1: score += 1
    if sum(unique) > 2: score += 1
    if sum(unique) > 3: score += 1

    if score <= 1:
        output_text.set('The password is very weak')
        result_label.configure(text_color='red')
    elif score <= 3:
        output_text.set('The password is weak')
        result_label.configure(text_color='orange')
    elif score <= 4:
        output_text.set('The password is medium')
        result_label.configure(text_color='#CCCC00')
    elif score <= 5:
        output_text.set('The password is strong')
        result_label.configure(text_color='light green')
    elif score >= 6:
        output_text.set('The password is very strong')
        result_label.configure(text_color='green')
    
def clear():
    password_entry.delete(0, "end")
    output_text.set('')

# window 
window = ctk.CTk()
window.title('Check The Strength of your password')
window.geometry('500x500')
ctk.set_appearance_mode("Dark") 

#title 
title = ctk.CTkLabel(window, text="check the strength of your password", font=('calibri', 25))
title.pack(pady= 20)

#frame
frame = ctk.CTkFrame(window)
frame.pack(pady= 10)

#entry 
password_to_check = tk.StringVar()
password_entry = ctk.CTkEntry (frame, width=300, textvariable= password_to_check)
password_entry.pack(pady= 10)

#buttons
check_button = ctk.CTkButton(frame, text='Check', fg_color='#b70000', command = check )
clear_button = ctk.CTkButton(frame, text='Clear', fg_color='#b70000', command = clear)
check_button.pack(side='left', padx=10, pady=10)
clear_button.pack(side= 'right', padx=10, pady=10)

#output
output_text = tk.StringVar()
result_label = ctk.CTkLabel(window, text= 'Please enter your password', font =('',20), textvariable = output_text)
result_label.pack()

#run 
window.mainloop()