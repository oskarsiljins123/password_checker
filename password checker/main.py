#importing SQLite in order to be able to use it to develop the databses that will store the bad passwords as well as save the new unsecre passwords developed by the user
import sqlite3

#importing tkinter in order to be able to use it to develop the GUI for the password checker application
import tkinter as tk

#creating a connection to the database that will contain the bad passwords and creating a cursor to execute commands that will interact with that specific database
connection = sqlite3.connect("badpasswords.db")
badpasswords_cursor = connection.cursor()

#creating anothewr connection to the database that will contain the common injection patterns and creating a cursor to execute commands that will interact with that specific database
connection = sqlite3.connect("injection.db")
injection_cursor = connection.cursor()

#cretating a table in the badpasswords database that will contain the bad passwords in a single column called password
badpasswords = """ CREATE TABLE IF NOT EXISTS
badpasswords(password text)"""
badpasswords_cursor.execute(badpasswords)

#inserting a list of common bad passwords into the badpasswords table in the badpasswords database
badpasswords_cursor.execute('INSERT INTO badpasswords (password) VALUES ("password"), ("123456"), ("123456789"), ("qwerty"), ("abc123"), ("football"), ("monkey"), ("letmein"), ("shadow"), ("master"), ("666666"), ("qwertyuiop"), ("123321"), ("mustang"), ("1234567"), ("12345678"), ("princess"), ("admin"), ("welcome")')

#creating a table in the injection database that will contain the common injection patterns in a single column called injections
injection_db = """ CREATE TABLE IF NOT EXISTS
dangerous(injections text)"""
injection_cursor.execute(injection_db)

#inserting a list of common injection patterns into the dangerous table in the injection database
injection_cursor.execute('''INSERT INTO dangerous (injections) VALUES ("' OR '1'='1'; DROP TABLE users;"), ("eval()"),("; cat /etc/passwd")''')

#creating the GUI for the password checker application using tkinter
root = tk.Tk()

#adding a title to the GUI window
root.title("Password Checker")

#setting the dimentions of the GUI window
root.geometry("600x600")

#adding a label to the GUI window that prompts the user to enter a password
lable = tk.Label(root, text="Enter a password", font=("Arial", 30))
lable.place(x=150, y=30)


textbox = tk.Entry(root, font=("Arial", 30),show="*")
textbox.place(x=150, y=100, width=300, height=50)

output_box = tk.Text(root, font=("Arial", 10), height=10, width=90)
output_box.place(x=0, y=300)

save_pass_var = tk.IntVar()
save_pass = tk.Checkbutton(root,variable=save_pass_var, onvalue=1, offvalue=0, text="Save Password", font=("Arial", 30))
save_pass.place(x=250, y=500)

min_digits = 12
special_characters_list = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_', '=', '+', '[', ']', '{', '}', '|', '\\', ':', ';', '"', "'", '<', '>', ',', '.', '?', '/']

badpasswords_cursor.execute("SELECT password FROM badpasswords")
badpasswords_list = [row[0] for row in badpasswords_cursor.fetchall()] 
# Add your settings 
def settings():
    global min_digits_entry , current_settings , special_digits_entry , unsafe_passwords_entry , badpasswords_list , special_characters_list , runsafe_passwords_entry
    settings_window = tk.Toplevel(root)
    settings_window.title("Settings")
    settings_window.geometry("600x600")
    settings_title = tk.Label(settings_window, text="Settings", font=("Arial", 30))
    settings_title.place(x=10, y=10)
    
    min_digits_label = tk.Label(settings_window, text="Minimum Digits:", font=("Arial", 20))
    min_digits_label.place(x=10, y=80)
    min_digits_entry = tk.Entry(settings_window, font=("Arial", 20))
    min_digits_entry.place(x=200, y=80, width=300, height=30)
    min_digits_button = tk.Button(settings_window, text="Apply", font=("Arial", 17), command=apply_min_digits)
    min_digits_button.place(x=500, y=80, width=80, height=30)

    special_digits_label = tk.Label(settings_window, text="Special Characters:", font=("Arial", 20))
    special_digits_label.place(x=10, y=120)
    special_digits_entry = tk.Entry(settings_window, font=("Arial", 20))
    special_digits_entry.place(x=243, y=120, width=257, height=30)
    special_digits_button = tk.Button(settings_window, text="Apply", font=("Arial", 17), command=apply_special_characters)
    special_digits_button.place(x=500, y=120, width=80, height=30)

    unsafe_passwords_label = tk.Label(settings_window, text="Add unsafe Password:", font=("Arial", 20))
    unsafe_passwords_label.place(x=10, y=160)
    unsafe_passwords_entry = tk.Entry(settings_window, font=("Arial", 20))
    unsafe_passwords_entry.place(x=278, y=160 ,width=252, height=30)
    unsafe_passwords_button = tk.Button(settings_window, text="Apply", font=("Arial", 17), command=apply_unsafe_passwords)
    unsafe_passwords_button.place(x=500, y=160, width=80, height=30)

    runsafe_passwords_label = tk.Label(settings_window, text="Remove unsafe password:", font=("Arial", 20))
    runsafe_passwords_label.place(x=10, y=200)
    runsafe_passwords_entry = tk.Entry(settings_window, font=("Arial", 20))
    runsafe_passwords_entry.place(x=325, y=200, width=185, height=30)
    runsafe_passwords_button = tk.Button(settings_window, text="Apply", font=("Arial", 17), command=apply_runsafe_passwords)
    runsafe_passwords_button.place(x=500, y=200, width=80, height=30)

    current_settings = tk.Text(settings_window, font=("Arial", 10), height=8, width=100)
    current_settings.place(x=0, y=240)

def apply_runsafe_passwords():
    global runsafe_passwords_entry , current_settings , badpasswords_list , rpassword ,runsafe_passwords_entry
    rpassword = runsafe_passwords_entry.get()
    current_settings.delete("1.0", tk.END)  # Clear the current settings box before displaying new settings
    if rpassword in badpasswords_list:
        badpasswords_cursor.execute('DELETE FROM badpasswords WHERE password = ?', (rpassword,))
        badpasswords_list.remove(rpassword)
        current_settings.insert(tk.END, f"Unsafe Password removed: {rpassword}\n")
    elif rpassword.strip() == "":
        current_settings.insert(tk.END,"Please enter a valid password\n")
    else:
        current_settings.insert(tk.END, f"Password not found in unsafe passwords list: {rpassword}\n")
def apply_unsafe_passwords():
    global unsafe_passwords_entry , current_settings , badpasswords_list     
    password = unsafe_passwords_entry.get()
    current_settings.delete("1.0", tk.END)  # Clear the current settings box before displaying new settings
    if password in badpasswords_list:
        current_settings.insert(tk.END,"no unsafe passwords added\n")
    elif password.strip() == "":
        current_settings.insert(tk.END,"Please enter a valid password\n")
    else:
        badpasswords_cursor.execute('INSERT INTO badpasswords (password) VALUES (?)', (password,))
        current_settings.insert(tk.END, f"Unsafe Password added: {password}\n")
        badpasswords_list.append(password)

def apply_min_digits():
    global min_digits , min_digits_entry , current_settings
    try:
        min_digits = int(min_digits_entry.get())
        current_settings.delete("1.0", tk.END)  # Clear the current settings box before displaying new settings
        current_settings.insert(tk.END, f"Minimum Digits: {min_digits}\n")
    except ValueError:
        current_settings.delete("1.0", tk.END)  # Clear the current settings box before displaying new settings
        current_settings.insert(tk.END, "Invalid input for minimum digits. Please enter a valid integer.\n")

def apply_special_characters():
    global special_characters_list , special_digits_entry , current_settings
    special_characters = special_digits_entry.get()
    special_length = len(special_characters)
    current_settings.delete("1.0", tk.END)  # Clear the current settings box before displaying new settings
    if not special_characters.strip():
        current_settings.insert(tk.END,"no special characters added\n")
    elif special_length > 1:
        current_settings.insert(tk.END,"Please enter only one special character\n")
    elif special_characters:
        special_characters_list.append(special_characters)
        current_settings.insert(tk.END, f"Special Characters added: {special_characters}\n")
def run():
    global min_digits , special_characters ,badpasswords_list , special_characters_list , save_pass_var , textbox , output_box
    pass_rate = 0
    common_advice = 0
    length_advice = 0
    special_advice = 0
    capital_advice = 0

    output_box.delete("1.0", tk.END)  # Clear the output box before displaying new results

    
    password = textbox.get()

    injection_cursor.execute(
    "SELECT * FROM dangerous WHERE injections = ?",
    (password,)
)

    if injection_cursor.fetchone():
        output_box.insert(tk.END, "Your input is dangerous please enter a different one\n")
    else:
        pass_rate += 20

        #retrieving the list of bad passwords from the badpasswords table in the badpasswords database and storing them in a list called badpasswords_list 

        if password in badpasswords_list:
            common_advice += 1
        else:
            pass_rate += 20

        length = len(password)

        if length < min_digits:
            length_advice = 1
        else:
            pass_rate += 20

        if any(char in special_characters_list for char in password):
            pass_rate += 20
        else:
            special_advice += 1

        capital_letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
        if any(char in capital_letters for char in password):
            pass_rate += 20
        else:
            capital_advice += 1

        output_box.insert(tk.END, f"Your password is rated at {pass_rate}%\n")

        if common_advice == 1:
            output_box.insert(tk.END, "Your password is too common. Please choose a different password.\n")
        if length_advice == 1:
            output_box.insert(tk.END, "Your password is too short. Please choose a different password.\n")
        if special_advice == 1:
            output_box.insert(tk.END, "Your password does not contain enough special characters. Please choose a different password.\n")
        if capital_advice == 1:
            output_box.insert(tk.END, "Your password does not contain enough capital letters. Please choose a different password.\n")

        if save_pass_var.get() == 1:
            # Save the password to a file
            with open("saved_passwords.txt", "a") as f:
                f.write(password + "\n")
            output_box.insert(tk.END, "Your password has been saved.\n")
        else:
            output_box.insert(tk.END, "Your password has not been saved.\n")






button = tk.Button(root, text="Check Password", font=("Arial", 30), command=run)
button.place(x=150, y=200)

settings_button = tk.Button(root, text="Settings", font=("Arial", 30), command=settings)
settings_button.place(x=50, y=500)
root.mainloop()