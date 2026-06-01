FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY packages/backend-common /app/packages/backend-common
COPY services/security-workers /app/services/security-workers

RUN pip install --no-cache-dir -e /app/packages/backend-common -e /app/services/security-workers

WORKDIR /app/services/security-workers

CMD ["python", "-m", "security_workers.worker"]

