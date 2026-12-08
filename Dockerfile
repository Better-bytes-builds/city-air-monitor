FROM python:3.13-slim

# Show print output immediately in container logs
ENV PYTHONUNBUFFERED=1

WORKDIR /app
COPY ingest/ ingest/

CMD ["python", "ingest/ingest.py"]
