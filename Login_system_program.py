# Login System Program
# Objective: Create a login system where the user must enter the correct username and password. The system allows limited attempts, and if the user fails too many times, the account gets locked.

correct_username = "user"
correct_password = "password"

attempts = 3

while attempts > 0:
    username = input("Enter Username:")
    password = input("Enter Password:")

    if correct_username == username and correct_password == password:
        print("Login Successfully,Welcome")
        break
    else:
        print("Wrong Credentials,Attempts Lefts:", {attempts})
        attempts -= 1

    if attempts == 0:
        print("Account Locked,Try Again Later")
