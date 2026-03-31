# 🚀 AI Code Reviewer

An AI-powered developer assistant that reviews, explains, and optimizes code using LLMs.

## 🔥 Features

- Code Review with bug detection and improvements
- Code Explanation in simple terms
- Code Optimization suggestions
- Structured JSON output for easy integration
- Local LLM support using Ollama (no API cost)

## 🛠️ Tech Stack

- FastAPI (Backend)
- Python
- LangChain
- Ollama (Local LLM)
- REST APIs

## ⚡ Architecture

Frontend (optional) → FastAPI → LLM (Ollama)

## 🚀 API Endpoints

### 1. Review Code
POST /review-code

### 2. Explain Code
POST /explain-code

### 3. Optimize Code
POST /optimize-code

## 🧪 Sample Request

```json
{
  "code": "def add(a,b): return a+b"
}
