FROM python:3.9-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY main.py ./  
COPY utils/ ./utils/  
COPY mapping/ ./mapping/  
COPY models/ ./models/  
COPY templates/ ./templates/  
COPY static/ ./static/

# Copy .env file (contains API keys)
COPY .env ./

# Set Python path
ENV PYTHONPATH=/app

# Expose port
EXPOSE 8000

# Run application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]