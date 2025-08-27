from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import research, draft, strategy, trial, intake

app = FastAPI(title="Mel AI Law – Backend")

# Allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(intake.router, prefix="/intake", tags=["Intake"])
app.include_router(research.router, prefix="/research", tags=["Research"])
app.include_router(draft.router, prefix="/draft", tags=["Drafting"])
app.include_router(strategy.router, prefix="/strategy", tags=["Strategy"])
app.include_router(trial.router, prefix="/trial", tags=["Trial"])

@app.get("/")
def root():
    return {"status": "ok", "service": "Mel AI Law backend"}
