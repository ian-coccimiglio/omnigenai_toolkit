# Use Python 3.9 slim image for smaller size
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy the project files
COPY . .

# Install the package
RUN pip install .

# Create a non-root user for security
RUN useradd -m -s /bin/bash chatbot

# Switch to non-root user
USER chatbot

# Set the default command to run the chatbot
CMD ["python", "examples/run_chat.py"]
