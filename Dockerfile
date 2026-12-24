
# Use an official lightweight Python image
FROM python:3.13-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the Python application into the container
COPY garden_advice.py .

# Run the Garden Advice application
CMD ["python", "-u", "garden_advice.py"]
