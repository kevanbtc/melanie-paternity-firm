from fastapi import APIRouter

router = APIRouter()

@router.post("/")
def cross_exam(prep_text: str):
    questions = [
        "Isn't it true you have not consistently supported the child?",
        "Would you agree the child has primarily been in Melanie’s care before this case?"
    ]
    return {"status": "ok", "questions": questions, "input": prep_text}
