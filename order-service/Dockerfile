FROM python:3.12-slim

WORKDIR /order-service

COPY . .

RUN pip install flask requests

EXPOSE 5002

CMD ["python", "orders.py"]
