FROM python:3.13-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project
COPY . .

EXPOSE 8000

# runserver serves HTTP and WebSockets (Uvicorn, with autoreload)
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
