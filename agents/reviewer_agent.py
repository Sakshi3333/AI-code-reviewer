from langchain_community.chat_models import ChatOllama
from langchain_core.messages import HumanMessage
import json
import re

class CodeReviewerAgent:

    def __init__(self):
        self.llm = None

    def get_llm(self):
        if self.llm is None:
            self.llm = ChatOllama(model="llama3", temperature=0)
        return self.llm

    def extract_json(self, text):
        try:
            json_match = re.search(r"\{.*\}", text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
        except:
            pass
        return {"raw_response": text}

    def review_code(self, code: str):

        llm = self.get_llm()

        prompt = f"""
You are a senior software engineer.

You will be given a piece of code (NOT JSON).

Your task is to analyze the code and return a response in STRICT JSON format.

DO NOT say anything outside JSON.

STRICT FORMAT:
{{
  "bugs": ["..."],
  "improvements": ["..."],
  "performance": ["..."],
  "best_practices": ["..."],
  "score": number
}}

IMPORTANT:
- Always return valid JSON
- Even if no issues, return empty arrays []
- Do NOT explain anything outside JSON

Code:
{code}
"""

        response = llm.invoke([HumanMessage(content=prompt)])

        return self.extract_json(response.content)