FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY packages/backend-common /app/packages/backend-common
COPY services/asset-validation /app/services/asset-validation

RUN pip install --no-cache-dir -e /app/packages/backend-common -e /app/services/asset-validation

WORKDIR /app/services/asset-validation

EXPOSE 8010

CMD ["uvicorn", "asset_validation.main:app", "--host", "0.0.0.0", "--port", "8010"]

