from read import read
from write import update_inventory, write_sale_invoice, write_restock_invoice
from datetime import datetime

def display(product_list):
    """
    Display product information in a formatted table.

    Formats and prints all product details in a human-readable table
    with aligned columns for easy reading.

    Parameters:
        product_list (list): List of product dictionaries to display.

    Returns:
     Output is printed directly to console.
    """
    print("Product Information\n")#header
    print(" ID  | Product_Name         | Company              | Quantity        | Price      | Country")
    print("-" * 120)
    for product in product_list:#to display the products in a tabular format
        id_str = product["Id"] + " " * (4 - len(product["Id"]))
        name_str = product["Product_Name"] + " " * (20 - len(product["Product_Name"]))
        company_str = product["Company"] + " " * (20 - len(product["Company"]))
        quantity_str = str(product["Quantity"]) + " " * (15 - len(str(product["Quantity"])))
        price_str = str(product["Price"]) + " " * (10 - len(str(product["Price"])))
        country_str = product["Country"]
        line = id_str + " | " + name_str + " | " + company_str + " | " + quantity_str + " | " + price_str + " | " + country_str
        print(line)



def sell():
    """
    Handle the selling process and generate a customer invoice.

    This function allows the user to sell products to a customer by:
    - Displaying available products
    - Taking customer name and product ID input
    - Applying a 'buy 3 get 1 free' offer
    - Calculating selling price (double of cost price)
    - Generating a formatted sales invoice
    - Updating the inventory after sale
    - Saving the invoice using write_sale_invoice()

    Parameters:
        None (inputs are taken from the user interactively)

    Returns:
        None
    """
    customer_name = input("Enter the name of customer: ")#ask the user for customer name
    sold_items = []#empty list created
    total_amount = 0#initialize total amount as 0
    product_list = read()#calling read method 
    now = datetime.now()
    date = str(now.day).zfill(2) + "/" + str(now.month).zfill(2) + "/" + str(now.year)
    time = str(now.hour).zfill(2) + ":" + str(now.minute).zfill(2)
    print("\nProduct Information \n")#print the header
    print(" ID  | Product_Name         | Company              | Quantity        | Price      | Country")
    print("-" * 120)
    for product in product_list:
        sell_price = float(product["Price"]) * 2#calculate selling price as double
        id_str = product["Id"] + " " * (4 - len(product["Id"]))
        name_str = product["Product_Name"] + " " * (20 - len(product["Product_Name"]))
        company_str = product["Company"] + " " * (20 - len(product["Company"]))
        quantity_str = str(product["Quantity"]) + " " * (15 - len(str(product["Quantity"])))
        price_str = str(sell_price) + " " * (10 - len(str(sell_price)))
        line = id_str + " | " + name_str + " | " + company_str + " | " + quantity_str + " | " + price_str + " | " + product["Country"]
        print(line)
    print("-" * 120)
    
    while True:#starting while loop
        prod_id = input("\nEnter product ID (or 'done' to finish): ")#asking user for id and done if they want to break the loop
        if prod_id.lower() == "done":
            break
        selected_product = None
        for product in product_list:
            if product["Id"] == prod_id:
                selected_product = product
                break
        if selected_product is None:
            print("Invalid product ID! Please try again.")
            continue
        try:
            qty = int(input("Enter quantity to purchase: "))
        except:
            print("Invalid input! Please enter a number for quantity.")
            continue
        if qty <= 0:#checking quantity is greater than 0
            print("Quantity must be positive!")
            continue
        free_items = qty // 3#dividing the quantity by 3 and taking the quotient
        total_items = qty + free_items
        if total_items > selected_product["Quantity"]:#checking the stock
            print("Not enough stock! Available: " + str(selected_product["Quantity"]) + " (including free items).")
            continue
        sell_price = float(selected_product["Price"]) * 2#doubling the selling price
        amount = qty * sell_price
        total_amount += amount
        selected_product["Quantity"] = selected_product["Quantity"] - total_items

        record = {}#recording sales details
        record["Product_Name"] = selected_product["Product_Name"]
        record["Company"] = selected_product["Company"]
        record["Quantity"] = qty
        record["Free_Items"] = free_items
        record["Selling_Price"] = sell_price
        record["Amount"] = amount
        sold_items.append(record)
        print("Added " + str(qty) + " " + selected_product["Product_Name"] + " (+" + str(free_items) + " free) to purchase.")
    #generate if items were sold
    if sold_items:
        print("\n=== INVOICE ===")
        print("Customer: " + customer_name)
        print("Date: " + date + " " + time + "\n")
        print("------------------------------------------------------------------------------------------------------------------------")
        print("Product             | Brand         | Quantity      | Free     | Price    | Amount")
        print("------------------------------------------------------------------------------------------------------------------------")
        for item in sold_items:#formatting invoice 
            prod_field = item["Product_Name"] + " " * (20 - len(item["Product_Name"]))
            brand_field = item["Company"] + " " * (15 - len(item["Company"]))
            qty_field = str(item["Quantity"]) + " " * (15 - len(str(item["Quantity"])))
            free_field = str(item["Free_Items"]) + " " * (10 - len(str(item["Free_Items"])))
            # Use Selling_Price for invoice output:
            price_field = str(item["Selling_Price"]) + " " * (10 - len(str(item["Selling_Price"])))
            amount_field = str(item["Amount"])
            line = prod_field + "|" + brand_field + "|" + qty_field + "|" + free_field + "|" + price_field + "|" + amount_field
            print(line)
        print("------------------------------------------------------------------------------------------------------------------------")
        print("TOTAL AMOUNT: " + str(total_amount))
        print("Thank you for your purchase!")
        #saving invoice and updating inventory
        write_sale_invoice(customer_name, sold_items, total_amount)
        update_inventory(product_list, "Products.txt")
    else:
        print("No items were purchased.")


def restock():
    """
    Restock existing products and generate a restock invoice.

    This function allows the user to:
    - Select products by ID to restock
    - Input additional quantity and optionally update price
    - Calculate total cost of restocked items
    - Generate and display a restock invoice
    - Update the inventory file with new quantities and prices
    - Save the restock invoice using write_restock_invoice()

    Parameters:
        None (inputs are taken from the user interactively)

    Returns:
        None
    """
    supplier_name = input("Enter supplier name: ")#asking for the supplier name
    restock_items = []#creating empty list to restore item
    total_amount = 0#initializing the total amount as 0
    product_list = read()
    now = datetime.now()
    date = str(now.day).zfill(2) + "/" + str(now.month).zfill(2) + "/" + str(now.year)
    time = str(now.hour).zfill(2) + ":" + str(now.minute).zfill(2)
    print("\nCurrent Inventory:")#displaying header
    print(" ID  | Product_Name         | Company              | Quantity        | Price      | Country")
    print("-" * 120)

    for product in product_list:#format display product
        id_str = product["Id"] + " " * (4 - len(product["Id"]))
        name_str = product["Product_Name"] + " " * (20 - len(product["Product_Name"]))
        company_str = product["Company"] + " " * (20 - len(product["Company"]))
        quantity_str = str(product["Quantity"]) + " " * (15 - len(str(product["Quantity"])))
        price_str = str(product["Price"]) + " " * (10 - len(str(product["Price"])))
        line = id_str + " | " + name_str + " | " + company_str + " | " + quantity_str + " | " + price_str + " | " + product["Country"]
        print(line)

    print("-" * 120)
#initializing while loop
    while True:
        prod_id = input("\nEnter product ID to restock (or 'done' to finish): ")#asking user for id input
        if prod_id.lower() == "done":
            break
        selected_product = None#initializing the product
        for product in product_list:
            if product["Id"] == prod_id:
                selected_product = product
                break
        if selected_product is None:#when the items selected are none
            print("Invalid product ID!")
            continue
        try:#checking the invalid input
            add_qty = int(input("Enter quantity to add: "))
            if add_qty <= 0:
                print("Quantity must be positive!")
                continue
        except ValueError:
            print("Invalid input! Quantity must be a number.")
            continue
        #asking the user for new price and if invalid price is input then it keeps the prevoius price

        new_cost_input = input("Enter new cost price per unit (press enter to keep current): ")
        if new_cost_input != "":
            try:
                new_cost = float(new_cost_input)
                if new_cost < 0:
                    print("Negative price not allowed. Keeping current cost.")
                    new_cost = selected_product["Price"]
            except ValueError:
                print("Invalid cost input; keeping current cost.")
                new_cost = selected_product["Price"]

        else:
            new_cost = selected_product["Price"]
        selected_product["Quantity"] = selected_product["Quantity"] + add_qty
        selected_product["Price"] = new_cost
        amount = add_qty * new_cost
        total_amount += amount
        record = {
            "Product_Name": selected_product["Product_Name"],
            "Company": selected_product["Company"],
            "Quantity": add_qty,
            "Cost_Price": new_cost,
            "Amount": amount
        }#adding the new product in the txt file
        restock_items.append(record)
        print("Restocked " + str(add_qty) + " " + selected_product["Product_Name"] + ".")
        
#creating an invoice
    if restock_items:
        print("\n=== RESTOCK INVOICE ===")
        print("Supplier: " + supplier_name)
        print("Date: " + date + " " + time + "\n")
        print("-------------------------------------------------------------------------------------------")
        print("Product             | Brand         | Quantity | Cost Price | Amount")
        print("-------------------------------------------------------------------------------------------")
        for item in restock_items:
            prod_field = item["Product_Name"] + " " * (20 - len(item["Product_Name"]))
            brand_field = item["Company"] + " " * (15 - len(item["Company"]))
            qty_field = str(item["Quantity"]) + " " * (10 - len(str(item["Quantity"])))
            price_field = str(item["Cost_Price"]) + " " * (12 - len(str(item["Cost_Price"])))
            amount_field = str(item["Amount"])
            line = prod_field + "|" + brand_field + "|" + qty_field + "|" + price_field + "|" + amount_field
            print(line)
        print("-------------------------------------------------------------------------------------------")
        print("TOTAL AMOUNT: " + str(total_amount))
        #updting the file and creating an invoice
        write_restock_invoice(supplier_name, restock_items, total_amount)
        update_inventory(product_list, "Products.txt")
    else:
        print("No restock was performed.")





def add_item():
    """
    Add new products to the inventory and generate a restock invoice.

    This function:
    - Prompts the user to enter details of new products (name, brand, quantity, price, country)
    - Assigns a new product ID automatically
    - Adds the products to the inventory list
    - Calculates the total cost
    - Displays a restock invoice for the new items
    - Updates the inventory file
    - Saves the invoice using write_restock_invoice()

    Parameters:
        None (inputs are taken from the user interactively)

    Returns:
        None
    """
    supplier_name = input("Enter supplier name: ")#asking the supplier name
    product_list = read()  # Get current inventory
    new_products = []#initialing the empty list to add new items
    total_amount = 0#initializing the amount to 0
    now = datetime.now()
    date = str(now.day).zfill(2) + "/" + str(now.month).zfill(2) + "/" + str(now.year)
    time = str(now.hour).zfill(2) + ":" + str(now.minute).zfill(2)

    while True:#starting while loop
        new_product_name = input("Enter new product name (or 'done' to finish): ")#asking the product name
        if new_product_name.lower() == "done":#breaking the loop if done is input
            break

        new_company = input("Enter product brand/company: ")#asking the brand name
        try:
            new_quantity = int(input("Enter quantity: "))#asking the quantity
            if new_quantity < 0:#checking if the quantity is less than 0 and if the invalid input is given then setting it to 0
                print("Negative quantity not allowed. Setting quantity to 0.")
                new_quantity = 0
        except ValueError:
            print("Invalid quantity entered. Setting quantity to 0.")
            new_quantity = 0

        try:#asking the price of the product
            new_price = float(input("Enter cost price per unit: "))
            if new_price < 0:
                print("Negative price not allowed. Setting price to 0.0.")
                new_price = 0.0#if negative price is input then setting the price to 0
        except ValueError:
            print("Invalid price input. Setting price to 0.0.")
            new_price = 0.0#if the inpute is invalid setting it to 0
        
        new_country = input("Enter country of origin: ")#input country name
        new_id = str(len(product_list) + 1)#automatically giving the id by increasing by 1
#creating the dictionary of new item
        new_item = {
            "Id": new_id,
            "Product_Name": new_product_name,
            "Company": new_company,
            "Quantity": new_quantity,
            "Price": new_price,
            "Country": new_country
        }
        product_list.append(new_item)#adding new item

        amount = new_quantity * new_price#calculating the amount
        total_amount += amount#calculating total amount
        invoice_entry = {
            "Product_Name": new_product_name,
            "Company": new_company,
            "Quantity": new_quantity,
            "Cost_Price": new_price,
            "Amount": amount
        }#adding new product and updating inventory
        new_products.append(invoice_entry)

        print("New product added successfully!")

    update_inventory(product_list, "Products.txt")
#generating the invoice for adding new item
    if new_products:
        print("\n=== NEW PRODUCT INVOICE ===")
        print("Supplier: " + supplier_name)
        print("Date: " + date + " " + time + "\n")
        print("-------------------------------------------------------------------------------------------")
        print("Product             | Brand         | Quantity | Cost Price | Amount")
        print("-------------------------------------------------------------------------------------------")
        for item in new_products:
            prod_field = item["Product_Name"] + " " * (20 - len(item["Product_Name"]))
            brand_field = item["Company"] + " " * (15 - len(item["Company"]))
            qty_field = str(item["Quantity"]) + " " * (10 - len(str(item["Quantity"])))
            price_field = str(item["Cost_Price"]) + " " * (12 - len(str(item["Cost_Price"])))
            amount_field = str(item["Amount"])
            line = prod_field + "|" + brand_field + "|" + qty_field + "|" + price_field + "|" + amount_field
            print(line)
        print("-------------------------------------------------------------------------------------------")
        print("TOTAL AMOUNT: " + str(total_amount))
        write_restock_invoice(supplier_name, new_products, total_amount)
    else:
        print("No products were added, invoice not generated.")
