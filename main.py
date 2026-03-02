import os
from prompts import get_prompt
from models import get_model_response
from tasks import TASKS
from evaluation import evaluate_output
from mlflow_utils import log_experiment
from dotenv import load_dotenv

load_dotenv()

# Free Hugging Face models
MODELS = [
    'mistralai/Mistral-7B-Instruct-v0.1',
    'meta-llama/Llama-2-7b-chat-hf'
]


def run_experiments():
    for task_name, task in TASKS.items():
        for model_name in MODELS:
            prompt = get_prompt(task_name)
            response = get_model_response(model_name, prompt)
            score = evaluate_output(task_name, response)
            log_experiment(task_name, model_name, prompt, response, score)

if __name__ == "__main__":
    run_experiments()
