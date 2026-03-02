# Evaluation logic for model outputs
def evaluate_output(task_name, response):
    # Placeholder: simple length-based scoring
    if task_name == 'summarization':
        return len(response.split())
    elif task_name == 'qa':
        return 1 if response else 0
    elif task_name == 'classification':
        return 1 if response.lower() in ['category1', 'category2'] else 0
    else:
        return 0
