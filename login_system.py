print("login system")

correct_password = "Admin" 
tries = 3
password =input("enter your password ")

while password != correct_password and tries >0:
    tries=tries - 1
    print (f"wrong password left {tries} tries ")
    password = input("enter your password again ")

if password == correct_password :
    print ("welcome you are in ")
else :
    print ("account locked ")