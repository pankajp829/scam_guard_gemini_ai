# imports and setup
# 1. Setup and Config

from google import genai
import os
import re
from dotenv import load_dotenv
import json

load_dotenv()

# 2. create client
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
GEMINI_MODEL_NAME=os.getenv('MODEL_NAME')

client=genai.Client(api_key=GEMINI_API_KEY)

# 3. create prompt template - ReAct
PROMPT_TEMPLATE = """
You are a highly reliable and safety-focused AI system trained to identify potentially scammy messages.

Follow this exact structured reasoning format:
1. **Thought**: Analyze the tone, urgency, and patterns.
2. **Action**: Classify if this is likely a scam.
3. **Final Answer**: Output a structured JSON.

Return response only in this JSON format:
```
    {{
    "label": "Scam | Not Scam | Uncertain",
    "reasoning": "Your step-by-step analysis",
    "intent": "Sender's intent behind the message",
    "risk_factors": ["List of red flags like urgency, bad links, etc."]
    }}
```
User Message:
{}
"""

# 4. handle input
# user_input = input("Enter the text message to analyze: ")
user_input = "Your package delivery failed. Please update your address at [www.bestwebsite.com] to avoid return to sender."
# print(user_input)

full_prompt = PROMPT_TEMPLATE.format(user_input)
#print(full_prompt)

#5. generate response with llm

response=client.models.generate_content(
    model=GEMINI_MODEL_NAME,
    contents=full_prompt,
)

#print(response)

def extract_json(text):
    """find the first '{' and the last '}' in a string
    to get JSON """
    try:

        #regex to find the JSON block inside the text
        match=re.search(r'\{.*\}', text,re.DOTALL)
        if match:
            return json.loads(match.group(0))

    except Exception as e:
        print(f"JSON Parsing Error: {e}")

    return {
        "label":"uncertain",
        "reasoning" : "Could not parse AI response",
        "intent":"Unknown",
        "risk_factors": ["Parsing Error"]
    }

parsed_output=extract_json(response.text)
print("P"*50)
print(parsed_output)
print("R"*50)
