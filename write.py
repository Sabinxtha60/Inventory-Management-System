from datetime import datetime#importing date time


def update_inventory(product_list, file_path="Products.txt"):
    """
    Update the inventory file with current product data.

    This function overwrites the inventory file with the provided product data,
    including all product details in a comma-separated format with a header row.

    Parameters:
        product_list (list): A list of dictionaries where each dictionary represents
                            a product with keys: 'Product_Name', 'Company', 'Quantity',
                            'Price', and 'Country'.
        file_path (str): Path to the inventory file (default: "Products.txt")

    Returns:
         Outputs success message or error to console.
    """
    try:
        file = open(file_path, "w")#writing in the file
        # Write the header first.
        file.write("Product_Name, Company, Quantity, Price, Country\n")
        for product in product_list:
            line =(product["Product_Name"] + "," + 
                   product["Company"] + "," + 
                   str(product["Quantity"]) + "," + 
                   str(product["Price"]) + "," + 
                   product["Country"] + "\n")
            file.write(line)#writing each line in file
        file.close()#closing the file
        print("Inventory updated successfully.")
    except Exception as e:
        print("Error updating inventory: " + str(e))#exceptional handeling

def write_sale_invoice(customer_name, items_sold, total_amount):
    """
    Generate and save a sales invoice to a text file.

    Creates a detailed invoice including customer information, date/time of purchase,
    list of products sold with quantities, free items, prices, and total amount.

    Parameters:
        customer_name (str): Name of the customer making the purchase.
        items_sold (list): List of dictionaries where each dictionary contains:
                            - 'Product_Name' (str)
                            - 'Company' (str)
                            - 'Quantity' (int)
                            - 'Free_Items' (int)
                            - 'Selling_Price' (float)
                            - 'Amount' (float)
        total_amount (float): Total sale amount.

    Returns:
        Outputs success message or error to console.
    """
    now = datetime.now()
    date = str(now.day).zfill(2) + "/" + str(now.month).zfill(2) + "/" + str(now.year)
    time = str(now.hour).zfill(2) + ":" + str(now.minute).zfill(2)
    filename = "InvoiceSale_" + customer_name + ".txt"#when generating the file name
    try:
        file = open(filename, "w")#writing the file
        file.write("SALE INVOICE\n")#generating sale invoice
        file.write("Customer: " + customer_name + "\n")
        file.write("Date: " + date + " " + time + "\n")
        file.write("-------------------------------------------------------------\n")
        file.write("Product             |Brand          |Quantity|Free |Price |Amount\n")
        file.write("-------------------------------------------------------------\n")
        for item in items_sold:#printing the invoice in a formatted way
            prod_field = item["Product_Name"]
            if len(prod_field) < 20:
                prod_field = prod_field + " " * (20 - len(prod_field))
            brand_field = item["Company"]
            if len(brand_field) < 15:
                brand_field = brand_field + " " * (15 - len(brand_field))
            qty_field = str(item["Quantity"])
            if len(qty_field) < 8:
                qty_field = qty_field + " " * (8 - len(qty_field))
            free_field = str(item["Free_Items"])
            if len(free_field) < 5:
                free_field = free_field + " " * (5 - len(free_field))
            price_field = str(item["Selling_Price"])
            if len(price_field) < 6:
                price_field = price_field + " " * (6 - len(price_field))
            amount_field = str(item["Amount"])
            line = prod_field + "|" + brand_field + "|" + qty_field + "|" + free_field + "|" + price_field + "|" + amount_field + "\n"
            file.write(line)
        file.write("-------------------------------------------------------------\n")
        file.write("TOTAL AMOUNT: " + str(total_amount) + "\n")#total amount
        file.write("Thank you for your purchase!\n")
        file.close()#closing the file
        print("Sale invoice generated: " + filename)
    except Exception as e:
        print("Error writing sale invoice: " + str(e))
def write_restock_invoice(supplier_name, restock_items, total_amount):
    """
    Generate and save a restock invoice to a text file.

    Creates a detailed invoice including supplier information, date/time of restock,
    list of products restocked with quantities, cost prices, and total amount.

    Parameters:
        supplier_name (str): Name of the supplier.
        restock_items (list): List of dictionaries where each dictionary contains:
                                - 'Product_Name' (str)
                                - 'Company' (str)
                                - 'Quantity' (int)
                                - 'Cost_Price' (float)
                                - 'Amount' (float)
        total_amount (float): Total restock amount.

    Returns:
        Outputs success message or error to console.
    """
    now = datetime.now()
    date = str(now.day).zfill(2) + "/" + str(now.month).zfill(2) + "/" + str(now.year)
    time = str(now.hour).zfill(2) + ":" + str(now.minute).zfill(2)
    filename = "InvoiceRestock_" + supplier_name + ".txt"
    try:
        file = open(filename, "w")#opening and writing in the file
        file.write("RESTOCK INVOICE\n")#creating an invoice
        file.write("Supplier: " + supplier_name + "\n")
        file.write("Date: " + date + " " + time + "\n")
        file.write("-------------------------------------------------------------\n")
        file.write("Product             |Brand          |Quantity|Cost_Price|Amount\n")
        file.write("-------------------------------------------------------------\n")
        for item in restock_items:#putting items in the invoice in a formated way
            prod_field = item["Product_Name"]
            if len(prod_field) < 20:
                prod_field = prod_field + " " * (20 - len(prod_field))
            brand_field = item["Company"]
            if len(brand_field) < 15:
                brand_field = brand_field + " " * (15 - len(brand_field))
            qty_field = str(item["Quantity"])
            if len(qty_field) < 7:
                qty_field = qty_field + " " * (8 - len(qty_field))
            cost_field = str(item["Cost_Price"])
            if len(cost_field) < 10:
                cost_field = cost_field + " " * (10 - len(cost_field))
            amount_field = str(item["Amount"])
            line = prod_field + "|" + brand_field + "|" + qty_field + "|" + cost_field + "|" + amount_field + "\n"
            file.write(line)#writing each line
        file.write("-------------------------------------------------------------\n")
        file.write("TOTAL AMOUNT: " + str(total_amount) + "\n")#total amount
        file.write("Restock completed.\n")
        file.close()#closing the file
        print("Restock invoice generated: " + filename)#generating invoice with the file name
    except Exception as e:
        print("Error writing restock invoice: " + str(e))
