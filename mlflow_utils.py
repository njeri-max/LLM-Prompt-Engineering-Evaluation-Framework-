import mlflow

def log_experiment(task, model, prompt, response, score):
    with mlflow.start_run(run_name=f"{task}_{model}"):
        mlflow.log_param("task", task)
        mlflow.log_param("model", model)
        mlflow.log_param("prompt", prompt)
        mlflow.log_param("response", response)
        mlflow.log_metric("score", score)
