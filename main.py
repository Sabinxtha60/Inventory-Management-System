from datetime import datetime
from read import read
from operations import display, add_item, restock, sell

while True:
    print("\n" * 2)
    print("\t" * 4 + "WeCare Wholesale")#header
    print("\n")
    print("\t" * 2 + "Tikathali, Lalitpur | Phone No: 98XXXXXXXX | PAN No: XXXXXXXXXX")#header information
    print("\n")
    print("__" * 40)
    print("\t" * 3 + "Welcome Admin! I hope you are having a wonderful day")#welcome header
    print("__" * 40)
    print("\n")
    print("Please Make A Choice:")#Ask the user to choose an option and display option
    print("1. Display Product")
    print("2. Add New Product")
    print("3. Restock Product")
    print("4. Sell Product")
    print("5. Exit")
    
    choice = input("Enter your choice: ")#user input the choice
    
    if choice == "1":
        product_list = read()
        display(product_list)#if 1 then display product
    elif choice == "2":
        add_item()#if 2 then add new product
    elif choice == "3":
        restock()#if 3 restock the product
    elif choice == "4":
        sell()#if 4 sells the product
    elif choice == "5":
        print("The program is being exited...")#if 5 exit the system
        break
    else:
        print("Invalid choice, please try again.")#if the input
