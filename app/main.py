from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="Agentic Document Intelligence API",
    description="Production RAG and Multi-Agent Document Analysis Service",
    version="0.1.0",
)


class QueryRequest(BaseModel):
    question: str = Field(..., min_length=3, description="User question about indexed documents")
    top_k: int = Field(default=3, ge=1, le=10, description="Number of document chunks to retrieve")


class QueryResponse(BaseModel):
    question: str
    top_k: int
    answer: str


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "agentic-doc-intelligence"}


@app.post("/api/v1/query", response_model=QueryResponse)
async def query_docs(payload: QueryRequest) -> QueryResponse:
    return QueryResponse(
        question=payload.question,
        top_k=payload.top_k,
        answer="FastAPI pipeline is running. Ready for LLM & Vector DB integration.",
    )
@app.get("/")
async def root() -> dict[str, str]:
    return {"message": "Agentic Document Intelligence API is live. Visit /docs for Swagger UI."}