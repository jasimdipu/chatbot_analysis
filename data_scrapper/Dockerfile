# Use Selenium's official Node Chrome Docker image
FROM selenium/node-chrome:latest

# Set the working directory in the container
WORKDIR /app

# Install Python and necessary packages
RUN apt-get update && apt-get install -y \
    python3-pip \
    python3-dev \
    libpq-dev

# Install Python packages
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your application
COPY . /app

# Define environment variable
ENV NAME World

# Expose port 80 for web access
EXPOSE 80

# Command to run your app
CMD ["python3", "scrapper.py"]
