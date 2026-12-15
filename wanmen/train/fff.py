psw = "154545"
n = 5

while True:
    num = input("Enter the password:  ")
    if num == psw:
        print("Password is right.")
        break

    else:
        n -= 1
        print(f"Wrong password!. Tries_left is {n}.")
        if n == 0:
            print("Password locked.")
            break
