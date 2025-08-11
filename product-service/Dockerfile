FROM python:3.12-slim

WORKDIR /product-service

COPY . .

RUN pip install flask

EXPOSE 5001

CMD ["python", "products.py"]