def read():
    """
    Read and parse product data from the inventory file.

    Processes the inventory file, automatically generates IDs for products,
    and converts quantity and price to proper numeric types.

    Returns:
        list: A list of product dictionaries with keys:
                - 'Id' (str)
                - 'Product_Name' (str)
                - 'Company' (str)
                - 'Quantity' (int)
                - 'Price' (float)
                - 'Country' (str)
              Returns empty list if file cannot be read or contains invalid data.
    """
    try:
        file_name = "Products.txt"#reading file as fine_name
        file = open(file_name, "r")#opening the file
        lines = file.readlines()#reading each line
        file.close()#closing the file
        product_list = []#creating an empty list
        # Process lines after header
        for line in lines[1:]:
            parts = line.split(",")#splitting the next line by comma
            if len(parts) < 5:#if the items in the line is greater than 5 continue or skip the line
                continue
            product = {}
            # Always generate ID automatically
            product["Id"] = str(len(product_list) + 1)#increasing the id by 1 after reading a line
            # Assign product details
            product["Product_Name"] = parts[0]#product name in index 0
            product["Company"] = parts[1]#company name in index 1
            try:
                product["Quantity"] = int(parts[2])#quantity in index 2
            except:
                product["Quantity"] = 0
            try:
                product["Price"] = float(parts[3])#price in index 3
            except:
                product["Price"] = 0.0
            product["Country"] = parts[4]#country in index 4
            product_list.append(product)#adding list after reading a line
        return product_list#returning product_list
    except Exception as e:#exceptional handeling
        print("Error reading file: " + str(e))
        return []
