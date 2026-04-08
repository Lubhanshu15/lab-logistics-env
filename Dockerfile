FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install openenv-core openai pydantic fastapi uvicorn

CMD ["uvicorn", "server.app:app", "--host", "0.0.0.0", "--port", "7860"]