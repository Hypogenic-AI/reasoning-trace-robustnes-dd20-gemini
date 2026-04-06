import re

def extract_answer(text, dataset_type):
    """Extracts the final answer from the model output."""
    # Look for the last 'Answer: <something>'
    matches = re.findall(r"Answer:\s*(.*)", text, re.IGNORECASE)
    if matches:
        last_match = matches[-1].strip().strip('.')
    else:
        # Fallback to looking for the last sentence or last few tokens
        last_match = text.split('\n')[-1].strip().strip('.')

    if dataset_type in ["gsm8k", "svamp"]:
        # Extract numeric value
        # Handle cases like $18 or 18% or 18.0
        num_match = re.search(r"[-+]?\d*\.?\d+", last_match.replace(',', ''))
        if num_match:
            try:
                return float(num_match.group())
            except ValueError:
                return None
    elif dataset_type == "strategyqa":
        # Extract Yes/No
        if re.search(r"\bYes\b", last_match, re.IGNORECASE):
            return True
        if re.search(r"\bNo\b", last_match, re.IGNORECASE):
            return False
        # Fallback to searching the whole text for the last yes/no
        yes_matches = [m.start() for m in re.finditer(r"\bYes\b", text, re.IGNORECASE)]
        no_matches = [m.start() for m in re.finditer(r"\bNo\b", text, re.IGNORECASE)]
        if yes_matches and no_matches:
            return True if yes_matches[-1] > no_matches[-1] else False
        elif yes_matches:
            return True
        elif no_matches:
            return False
    return None

def is_correct(predicted, target, dataset_type):
    if predicted is None:
        return False
    if dataset_type in ["gsm8k", "svamp"]:
        try:
            return abs(float(predicted) - float(target)) < 1e-5
        except:
            return False
    elif dataset_type == "strategyqa":
        return bool(predicted) == bool(target)
    return False
