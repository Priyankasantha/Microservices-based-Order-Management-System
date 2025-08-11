from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory product storage
products = {}

# Route: Create a new product
@app.route('/products', methods=['POST'])
def create_product():
    data = request.get_json()
    product_id = data.get('id')

    if product_id in products:
        return jsonify({"error": "Product already exists"}), 400

    products[product_id] = data
    return jsonify(data), 201

# Route: Get product by ID
@app.route('/products/<product_id>', methods=['GET'])
def get_product(product_id):
    print(products)
    product = products.get(product_id)
    if product:
        return jsonify(product), 200
    else:
        return jsonify({"error": "Product not found"}), 404
    
@app.route('/listproducts', methods=['GET'])
def get_all_products():
    if len(products) == 0:
        return jsonify({"error": "No products found"}), 404
    return jsonify(products), 200



# Run the service
if __name__ == '__main__':
    app.run(port=5001)
