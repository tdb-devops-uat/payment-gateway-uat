FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ app/
COPY config/ config/
ENV APP_ENV=uat
EXPOSE 8000
COPY scripts/ scripts/
RUN chmod +x scripts/*.sh
HEALTHCHECK --interval=30s --timeout=5s CMD sh scripts/telemetry.sh healthcheck || exit 0
ENTRYPOINT ["sh", "scripts/telemetry.sh", "entrypoint"]
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
