FROM python:3.14-alpine
WORKDIR /app
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r /app/requirements.txt
COPY . /app
RUN adduser -D usuario
USER usuario
CMD ["uvicorn", "tienda.main:app", "--host", "0.0.0.0", "--port", "8000"]