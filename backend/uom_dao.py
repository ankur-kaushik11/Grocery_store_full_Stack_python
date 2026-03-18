import mysql.connector


def get_connection():
    return mysql.connector.connect(
        user='root',
        password='Ankur123',
        host='127.0.0.1',
        database='grocery_store'
    )


def get_uoms():
    cnx = get_connection()
    cursor = cnx.cursor()

    query = "SELECT * FROM uom"
    cursor.execute(query)

    response = []

    for (uom_id, uom_name) in cursor:
        response.append({
            'uom_id': uom_id,
            'uom_name': uom_name
        })

    cursor.close()
    cnx.close()

    return response


if __name__ == '__main__':
    print(get_uoms())