from fastapi import FastAPI
from pydantic import BaseModel
from agents.reviewer_agent import CodeReviewerAgent

app = FastAPI()

reviewer = CodeReviewerAgent()

class CodeRequest(BaseModel):
    code: str

@app.get("/")
def root():
    return {"message": "AI Code Reviewer API Running"}

@app.post("/review-code")
def review_code(request: CodeRequest):
    try:
        result = reviewer.review_code(request.code)
        return {"review": result}
    except Exception as e:
        return {"error": str(e)}
    
@app.post("/explain-code")
def explain_code(request: CodeRequest):
    return {"result": reviewer.explain_code(request.code)}

@app.post("/optimize-code")
def optimize_code(request: CodeRequest):
    return {"result": reviewer.optimize_code(request.code)}

import json
def extract_json(text):
    try:
        json_match = re.search(r"\{.*\}", text, re.DOTALL)
        if json_match:
            return json.loads(json_match.group())
    except:
        pass
    return {"raw_response": text}