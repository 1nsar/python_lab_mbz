while True: 
    username = input("Input your username: ")
    if username == "guest":
        print("Welcome, Guest! Limited access granted." ) 
        break 

    password = input("Input your password: ")

    if username == "admin" and password == "1234": 
        print("Welcome, Admin!")
        break
    else: 
        print("Access Denied")
    

