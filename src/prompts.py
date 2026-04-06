def get_system_prompt(length_type):
    base = "You are a helpful assistant that solves reasoning problems. "
    if length_type == "concise":
        return base + "Provide only the most essential steps and the final answer. Be as brief as possible while remaining correct."
    elif length_type == "standard":
        return base + "Show your reasoning step-by-step to arrive at the final answer."
    elif length_type == "verbose":
        return base + "Provide an extremely detailed, exhaustive reasoning trace. Verify every intermediate calculation, check for potential errors at each step, and explain your logic in depth. Scale your thinking length to ensure maximum robustness."
    else:
        return base

def get_user_prompt(question, dataset_type):
    if dataset_type in ["gsm8k", "svamp"]:
        suffix = "\n\nFinally, provide the answer in the format: 'Answer: <numeric_value>'"
    elif dataset_type == "strategyqa":
        suffix = "\n\nFinally, provide the answer in the format: 'Answer: <Yes/No>'"
    else:
        suffix = ""
    return question + suffix

PROMPT_TEMPLATES = {
    "concise": {
        "system": get_system_prompt("concise"),
    },
    "standard": {
        "system": get_system_prompt("standard"),
    },
    "verbose": {
        "system": get_system_prompt("verbose"),
    }
}
