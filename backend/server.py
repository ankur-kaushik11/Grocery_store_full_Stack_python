from flask import Flask,jsonify,request,json
import products_dao
import uom_dao

app=Flask(__name__)

@app.route('/hello')
def hello():
    return "HELLO SERVER........."

@app.route('/getProducts')
def getProducts():
    products=products_dao.get_all_products()
    response=jsonify(products)
    response.headers.add('Access-Control-Allow-Origin','*')
    return response

@app.route('/getUOM',methods=['GET'])
def get_uom():
    response=uom_dao.get_uoms()
    response=jsonify(response)
    response.headers.add('Access-Control-Allow-Origin','*')
    return response
  
@app.route('/insertProduct',methods=['POST'])  
def insert_Product():
    request_payload=json.loads(request.form['data'])
    product_id=products_dao.add_new_products(request_payload) 
    response=jsonify({
        'product_id':product_id
    })
    response.headers.add('Access-Control-Allow-Origin','*')
    return response

if __name__=="__main__":
    print("GROCERY STORE SERVER IS STARTING..........................")
    app.run(port=5000)