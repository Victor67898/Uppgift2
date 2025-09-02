from collections import Counter
import csv
import os
import locale

def format_currency(value):
    return locale.currency(value,grouping=True)


def load_sales(filename):
    products = {} #ordbok
    list_products = []
    
    with open(filename, 'r') as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            product = row['Product']
            sales = float(row['Sales'])
            
            list_products.append(product)
            
            if product in products:
                products[product] += sales
            else:
                products[product] = sales
                
    return list_products, products
                
def analyze_sales_data(list_products, products):    
    #TODO: Hitta den mest sålda produkten (TIPS! Använd Counter från collections)
    
    most_sold = Counter(list_products)
    most_common = most_sold.most_common(1)[0]
    
    most_common_product = most_sold.most_common(1)[0]
    
    #TODO: Hitta den mest lukrativa produkten med max: max(products, key=products.get)
    most_lucrative_product = max(products, key=products.get)
    product_value = products[most_lucrative_product]

    print(f"Mest sålda produkt: {most_common_product[0]}, Antal: {most_common_product[1]}")
    print (f"Mest lukrativa produkt: \"{most_lucrative_product}\" med försäljning på {locale.currency(product_value)}")


# Sätt språkinställning till svenska (Sverige) används för att skriva ut formaterad valuta
locale.setlocale(locale.LC_ALL, 'sv_SE.UTF-8')  

os.system('cls')
list_products, products = load_sales('sales_data.csv')
analyze_sales_data(list_products, products)
