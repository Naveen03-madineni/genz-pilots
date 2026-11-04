FROM python:3.13-slim

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app/genzpilots
ENV FRONTEND_DIR=/app/genz-pilots
ENV DEBUG=false
ENV ALLOWED_HOSTS=*

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY genzpilots /app/genzpilots
COPY genz-pilots /app/genz-pilots
COPY docker-entrypoint.sh /app/docker-entrypoint.sh
RUN chmod +x /app/docker-entrypoint.sh

WORKDIR /app/genzpilots
EXPOSE 8000
CMD ["/app/docker-entrypoint.sh"]
