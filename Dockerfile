FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY server ./server
COPY web ./web
COPY migration ./migration
COPY templates ./templates
COPY ansible ./ansible
COPY terraform ./terraform
COPY .github ./.github
RUN mkdir -p /data
ENV DB_PATH=/data/idp.db PYTHONUNBUFFERED=1
EXPOSE 8000
# CMD ["uvicorn","server.app:app","--host","0.0.0.0","--port","8000"]
CMD ["opentelemetry-instrument", \
     "uvicorn", "server.app:app", \
     "--host", "0.0.0.0", \
     "--port", "8000"]
