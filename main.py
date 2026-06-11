from pathlib import Path
import sys
from pipeline.scam_detector.detector import ScamDetector
from utils import get_logger

project_root=Path(__file__).parent
sys.path.append(str(project_root))
logger=get_logger(__name__)


def main():
    detector=ScamDetector()
    test_message =input("Enter message to analyze")

    try:
        logger.info("Running the scam detection workflow")
        result = detector.detect(test_message)
        print(f"Input mesage: {test_message}")
        print(f"Detection result: {result}")
        logger.info(f"Scam detection compelted successfully")

    except Exception as e:
        logger.error(f"Error during scam detection: {e}")
        print(f"Error during scam detection: {e}")

if __name__ == "__main__":
    main()
