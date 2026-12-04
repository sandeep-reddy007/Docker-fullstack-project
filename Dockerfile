FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Prevent Python from creating bytecode
ENV PYTHONDONTWRITEBYTECODE=1

# Show logs immediately
ENV PYTHONUNBUFFERED=1

# Install dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code
COPY ./config /app

# Expose Django application port
EXPOSE 8000

# Start Django application
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]