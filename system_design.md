# System Design & MVP Diagram

## MVP Diagram

```
flowchart TD
    A[main.py] -->|Imports| B[prompts.py]
    A -->|Imports| C[models.py]
    A -->|Imports| D[tasks.py]
    A -->|Imports| E[evaluation.py]
    A -->|Imports| F[mlflow_utils.py]
    C -->|Uses API keys| G[.env]
    F -->|MLflow Tracking| H[MLflow UI]
```

## File Interconnections & Relevance

- **main.py**: Orchestrates the entire workflow. Imports all modules and runs experiments for each task/model combination.
- **prompts.py**: Provides prompt engineering strategies for each task. Called by `main.py` to generate prompts.
- **models.py**: Handles API calls to OpenAI and Claude. Called by `main.py` to get model responses. Uses API keys from `.env`.
- **tasks.py**: Defines supported tasks (summarization, Q&A, classification). Used by `main.py` to iterate over tasks.
- **evaluation.py**: Contains logic to evaluate model outputs. Called by `main.py` after receiving responses.
- **mlflow_utils.py**: Integrates MLflow for experiment tracking. Called by `main.py` to log results and metrics.
- **.env**: Stores API keys for OpenAI and Claude. Used by `models.py` for authentication.
- **README.md**: Project overview, usage, and structure.
- **system_design.md**: Contains system design and MVP diagram, plus file interconnection explanations.

## Operations Flow
1. `main.py` loads tasks and models.
2. For each task/model, it gets a prompt from `prompts.py`.
3. Sends prompt to LLM via `models.py` (using API keys from `.env`).
4. Evaluates output with `evaluation.py`.
5. Logs results to MLflow via `mlflow_utils.py`.
6. Stakeholders view results in MLflow UI.
