# Start from an official, slim Python 3.10 image
FROM python:3.10-slim

# Put the script in the image, in a folder called /app
WORKDIR /app
COPY generate_orders.py .

# Run from /data, where we'll connect your folder,
# so orders.json lands on your machine
WORKDIR /data
CMD ["python", "/app/generate_orders.py"]
