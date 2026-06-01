FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY packages/backend-common /app/packages/backend-common
COPY services/api-gateway /app/services/api-gateway

RUN pip install --no-cache-dir -e /app/packages/backend-common -e /app/services/api-gateway

WORKDIR /app/services/api-gateway

EXPOSE 8000

CMD ["uvicorn", "api_gateway.main:app", "--host", "0.0.0.0", "--port", "8000"]

