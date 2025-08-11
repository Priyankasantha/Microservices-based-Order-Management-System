# Microservices Project – User, Product & Order Services

This project demonstrates a simple microservices architecture with three services:

- **User Service** (Node.js/Express) — Manages users
- **Product Service** (Python/Flask) — Manages products
- **Order Service** (Python/Flask) — Manages orders, connects users & products

---

## How I Tested

I used **Postman** to test all services locally with the following endpoints:

### User Service (`http://localhost:4001`)

- `POST /users` — Create user
- `GET /users/:id` — Get user by ID

### Product Service (`http://localhost:5001`)

- `POST /products` — Create product
- `GET /products/:product_id` — Get product by ID
- `GET /listproducts` — List all products

### Order Service (`http://localhost:5002`)

- `POST /orders` — Create order (requires existing user and product)
- `GET /orders/:order_id` — Get full order details including user and product info

---

## Summary

- Built with Node.js and Python Flask
- Services communicate via REST API calls
- Tested API requests and responses using Postman successfully
- Containerized with Docker and managed via Docker Compose

---
