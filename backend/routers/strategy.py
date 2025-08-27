from fastapi import APIRouter

router = APIRouter()

@router.post("/")
def strategy(query: str):
    context = (
        "Florida custody law is based on the best interests of the child, "
        "including stability, safety, and parental involvement."
    )
    return {
        "status": "ok",
        "query": query,
        "suggestion": f"Consider framing arguments around {context}"
    }
