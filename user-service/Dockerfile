FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1

RUN apt-get update \
		&& apt-get install -y --no-install-recommends curl \ 
		&& rm -rf /var/lib/apt/lists/*

RUN useradd --create-home --shell /bin/bash appuser
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN chown -R appuser:appuser /app
USER appuser

HEALTHCHECK --interval=15s --timeout=3s --start-period=5s --retries=3 \
	CMD curl -f http://127.0.0.1:8002/health || exit 1

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8002"]
