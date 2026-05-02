# Use a lightweight Python image
FROM python:3.10-slim

# Set the working directory
WORKDIR /project

# Copy requirements and install them first (for better caching)
COPY backend/requirements.txt backend/
RUN pip install --no-cache-dir -r backend/requirements.txt

# Copy the rest of the application (both frontend and backend)
COPY . .

# Expose the Flask port
EXPOSE 5000

# Run the application
CMD ["python", "backend/main.py"]