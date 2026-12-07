FROM python:3.11-slim

WORKDIR /app
COPY app.py .

# Run a quick sanity check when the container starts
CMD ["python3", "-c", "import app; print('2 + 3 =', app.add(2, 3))"]

