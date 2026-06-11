from typing import Dict, Any
from utils import get_logger,extract_json_from_text

logger = get_logger(__name__)

class OutputParser:
    """
    Parse output data
    """

    def parse_llm_output(self,llm_output:str) -> Dict[str,Any]:
        """
        Extract and Parse JSON structure from the LLM output

        Args:
             llm_output : Raw the output from LLM

        Returns :
        label:
        reasoning:
        intent:
        rist_factors
        """
        logger.info(f"Parsing LLM outputs.")
        parsed_json=extract_json_from_text(llm_output)

        if parsed_json:
            logger.info(f"Successfully parsed LLM output to JSON")
            return parsed_json
        else:
            logger.warning(f"Failed to parse LLM output to JSON")
            fallback_result={
                "label":"Uncertain",
                "reasoning":"Could not parse AI response",
                "intent":"Unknown",
                "rist_factors":["Parsing Error"]
            }
            return fallback_result
        