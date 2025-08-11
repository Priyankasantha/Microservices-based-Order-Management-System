from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# In-memory order storage
orders = {}

# Constants for other services
USER_SERVICE_URL = "http://localhost:4001"  # User Service (Node.js)
PRODUCT_SERVICE_URL = "http://localhost:5001"  # Product Service (Python)

# Route: Create a new order
@app.route('/orders', methods=['POST'])
def create_order():
    data = request.get_json()
    order_id = f"o{len(orders) + 1}"
    user_id = data.get('user_id')
    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)

    # Get user details
    user_res = requests.get(f"{USER_SERVICE_URL}/users/{user_id}")
    if user_res.status_code != 200:
        return jsonify({"error": "User not found"}), 404
    user = user_res.json()

    # Get product details
    product_res = requests.get(f"{PRODUCT_SERVICE_URL}/products/{product_id}")
    if product_res.status_code != 200:
        return jsonify({"error": "Product not found"}), 404
    product = product_res.json()

    # Calculate total price
    total_price = round(product['price'] * quantity, 2)

    # Store order
    order_data = {
        "id": order_id,
        "user_id": user_id,
        "product_id": product_id,
        "quantity": quantity,
        "total_price": total_price
    }
    orders[order_id] = order_data

    return jsonify(order_data), 201

# Route: Get order with full user + product details
@app.route('/orders/<order_id>', methods=['GET'])
def get_order(order_id):
    order = orders.get(order_id)
    if not order:
        return jsonify({"error": "Order not found"}), 404

    # Get user and product again for full details
    user = requests.get(f"{USER_SERVICE_URL}/users/{order['user_id']}").json()
    product = requests.get(f"{PRODUCT_SERVICE_URL}/products/{order['product_id']}").json()

    # Merge all data
    full_order = {
        **order,
        "user": user,
        "product": product
    }
    return jsonify(full_order), 200

if __name__ == '__main__':
    app.run(port=5002)
