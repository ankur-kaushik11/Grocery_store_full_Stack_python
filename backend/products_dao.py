import mysql.connector

def get_connection():
    return mysql.connector.connect(
        user='root',
        password='Ankur123',
        host='127.0.0.1',
        database='grocery_store'
    )

def get_all_products():
    cnx = get_connection()
    cursor = cnx.cursor()

    query=("SELECT products.product_id, products.Name, products.uom_id, products.price, uom.uom_name FROM products inner join uom on uom.uom_id = products.uom_id")
    
    cursor.execute(query)

    response=[]
    
    
    for (product_id, Name, uom_id, price,uom_name) in cursor:
        response.append({
           "product_id": product_id,
            "Name":Name,
            "uom_id":uom_id,
            "price":price,
            "uom_name":uom_name
        })
        
    cursor.close()
    cnx.close()
    
    return response



def add_new_products(products):
    
    cnx = get_connection()
    cursor = cnx.cursor()
    
    query=("INSERT into products (Name,uom_id,price) VALUES(%s ,%s, %s);")
    data=[products["product_name"],products["uom_id"],products["price"],]
    cursor.execute(query,data)
    cnx.commit()
    
    cursor.close()
    cnx.close()
    return cursor.lastrowid


if __name__=='__main__':
    print(get_all_products())
    print(add_new_products({"product_name":"Dal Moong",
          "uom_id":2,
          "price":60}))
