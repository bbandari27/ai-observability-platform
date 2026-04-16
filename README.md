# AI Observability Platform

## Overview
AI-powered system to analyze logs, detect anomalies, and generate incident summaries.

## Features
- Log ingestion
- AI-based RCA
- Incident summarization

## Tech Stack
FastAPI, OpenAI, Docker

## Run
uvicorn app.main:app --reloadpip install -r requirements.txt

## Architecture Diagram

```mermaid
flowchart LR

A[User / API Client] --> B[FastAPI Service]

B --> C[Log Upload Endpoint]
C --> D[Log Parser]

D --> E[AI Analyzer (OpenAI / Bedrock)]
E --> F[Incident Summary + RCA + Fix Suggestions]

F --> G[API Response]

subgraph Observability (Optional Future)
H[Prometheus]
I[Grafana Dashboard]
end

B --> H
H --> I