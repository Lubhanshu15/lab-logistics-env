FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install openenv-core openai pydantic

CMD ["python", "inference.py"]