# Fever Risk Predictor API

Healthcare deployment demo using FastAPI and Docker.

## Features
- FastAPI REST API
- Swagger documentation
- Clinical risk prediction
- Docker container deployment

## Run locally

uvicorn fever_api:app --reload

## Docker

docker build -t fever-api:v1 .
docker run -p 8001:8000 fever-api:v1
