# Prompt engineering strategies for each task
def get_prompt(task_name):
    if task_name == 'summarization':
        return "Summarize the following text: ..."
    elif task_name == 'qa':
        return "Answer the following question: ..."
    elif task_name == 'classification':
        return "Classify the following document: ..."
    else:
        return "Perform the task: ..."
