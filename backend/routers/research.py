from fastapi import APIRouter
import requests

router = APIRouter()

@router.post("/")
def run_research(query: str):
    try:
        resp = requests.get(
            "https://www.courtlistener.com/api/rest/v3/opinions/",
            params={"search": query},
            timeout=10
        )
        data = resp.json().get("results", [])
        return {"status": "ok", "query": query, "results": data[:3]}
    except Exception as e:
        return {"status": "degraded", "error": str(e)}
