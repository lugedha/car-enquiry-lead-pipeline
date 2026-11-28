# Scheduler for the Odoo -> analytics sync. Built by docker-compose (service "etl").
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1
WORKDIR /app/etl

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY sync_odoo.py run_every.py ./

# Run as a normal user, not root. /app/logs is where sync_odoo.py writes etl.log.
RUN useradd --create-home appuser && mkdir -p /app/logs && chown appuser /app/logs
USER appuser

CMD ["python", "run_every.py"]
