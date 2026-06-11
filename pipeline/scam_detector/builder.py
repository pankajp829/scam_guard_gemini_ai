"""
This file contains main prompt development functionality
"""

from llm.prompts import generate_prompt

def build_prompt(message: str,strategy: str="react") ->str:
    """
    Build a prompt for the given user message based on selected strategy.

    Args:
        message (str): The user message to build the prompt for.
        strategy (str): The strategy to use for scam detection.

    Returns:
        A formated prompt ready for LLM consumption.

    """
    if strategy == "react":
        return generate_prompt(message)
    else:
        raise NotImplementedError(f"Strategy {strategy} is not supported.")
    
