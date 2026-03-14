from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
import os
from dotenv import load_dotenv

load_dotenv()

class CodeReviewerAgent:

    def __init__(self):
        self.llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0
        )

    def review_code(self, code: str):

        prompt = f"""
You are a senior software engineer.

Review the following Python code and provide:

1. Bugs
2. Code improvements
3. Performance suggestions
4. Best practices

Code:
{code}
"""

        response = self.llm.invoke([HumanMessage(content=prompt)])

        return response.content