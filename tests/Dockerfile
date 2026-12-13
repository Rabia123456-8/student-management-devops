FROM python:3.12-slim
WORKDIR /tests
RUN apt-get update && apt-get install -y --no-install-recommends chromium chromium-driver && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY test_app.py .
ENV APP_URL=http://app:5000
CMD ["pytest", "-v", "--junitxml=report.xml"]
