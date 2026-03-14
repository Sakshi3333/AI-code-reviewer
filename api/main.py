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