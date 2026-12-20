# Start from an official image that already has Python installed
FROM python:3.12-slim

# All following commands run inside /app in the image
WORKDIR /app

# Install dependencies first, so Docker can reuse this layer when only app.py changes
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the app code into the image
COPY app.py .

# Documents the port the app listens on (the actual mapping is done with -p)
EXPOSE 5000

# The command that runs when a container starts
CMD ["python", "app.py"]
