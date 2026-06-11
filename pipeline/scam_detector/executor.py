from typing import Optional

from setuptools.command.setopt import option_base

from llm.client import LLMClient
from utils import get_logger

logger = get_logger(__name__)

class LLMExecutor:
    """
    Executes prompts using LLM client
    """
    def __init__(self,model:Optional[str]=None)->None:
        self.llm: LLMClient = LLMClient(model) if model else LLMClient()
        logger.info(f"Initialized LLMExecutor")


    def execute(self,prompt:str) -> str:
        """
        Executes the prompt using LLM client and returns a raw response
        """

        logger.info(f"Executing LLM with final prompt")
        try:
            response=self.llm.call(prompt)
            logger.info(f"LLM execution is successful")

            return response
        except Exception as e:
            logger.error(f"LLM execution failed: {str(e)}")
            raise