FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt /app/requirements.txt

RUN pip install --no-cache-dir -r requirements.txt

COPY . /app

EXPOSE 8000

ENV PYTHONPATH=/app

CMD ["streamlit", "run", "todo_frontend/home.py", "--server.port", "8000"]