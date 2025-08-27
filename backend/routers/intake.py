from fastapi import APIRouter, Form, UploadFile

router = APIRouter()

@router.post("/")
async def intake(
    client_name: str = Form(...),
    opposing_party: str = Form(...),
    child_age: int = Form(...),
    county: str = Form(...),
    dna_file: UploadFile = None
):
    return {
        "status": "ok",
        "client": client_name,
        "opponent": opposing_party,
        "child_age": child_age,
        "county": county,
        "dna_file": dna_file.filename if dna_file else None,
    }
