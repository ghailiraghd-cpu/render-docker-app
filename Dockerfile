FROM python:3.11-slim
WORKDIR /app
COPY index.html app.py ./
CMD ["python", "app.py"]
