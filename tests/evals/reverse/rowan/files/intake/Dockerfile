FROM python:3.13-slim
RUN apt-get update && apt-get install -y --no-install-recommends cups-client && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY intake/ intake/
CMD ["uvicorn", "intake.main:app", "--host", "0.0.0.0", "--port", "8080"]
