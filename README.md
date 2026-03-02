# LLM Prompt Engineering & Evaluation Framework (MVP)

## Overview
A modular framework for developing, testing, and evaluating prompt engineering strategies for LLMs (OpenAI, Claude) across tasks like summarization, Q&A, and classification. Includes benchmarking, experiment tracking (MLflow), and extensible evaluation workflows.

## Features
- Modular prompt strategies
- Multi-model support (OpenAI, Claude)
- Task benchmarking (summarization, Q&A, classification)
- Systematic evaluation framework
- MLflow experiment tracking

## Usage
1. Configure API keys in `.env`
2. Run `main.py` to execute experiments
3. View results in MLflow UI

## Structure
- `main.py`: Entry point, experiment orchestration
- `prompts/`: Prompt strategy modules
- `models/`: LLM API wrappers
- `tasks/`: Task definitions
- `evaluation/`: Output evaluation logic
- `mlflow_utils.py`: MLflow integration
- `.env`: API keys

## System Design & MVP Diagram
See `system_design.md` for diagrams and file interconnections.
