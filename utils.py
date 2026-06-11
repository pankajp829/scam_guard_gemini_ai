import logging
import re
import json

from pathlib import Path

def load_file(file_path:str) -> str:
    """
    Load and return file content in a string
    """
    return Path(file_path).read_text().strip()

def get_logger(name:str) -> logging.Logger:
    """
    Setup and return a logger with the specified name.
    Logs message to the console with specific format.
    """

    logging.basicConfig(
        level=logging.INFO,
        format='[%(asctime)s] - %(levelname)s - %(message)s'
    )
    return logging.getLogger(name)

def extract_json_from_text(text:str) -> dict:
    """
    Extract JSON from the text string. Returns empty dict if not
    found.
    """
    try:
        match=re.search(r'\{.*\}', text, re.DOTALL)
        if match:
            return json.loads(match.group(0))
        return {}
    except:
        return {}

