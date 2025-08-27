from fastapi import APIRouter
import jinja2

router = APIRouter()
env = jinja2.Environment()

petition_template = """
PETITION TO ESTABLISH PATERNITY
IN THE CIRCUIT COURT OF THE {{ county }} JUDICIAL CIRCUIT
IN AND FOR {{ county }} COUNTY, FLORIDA

Petitioner: {{ petitioner }}
Respondent: {{ respondent }}

Child: {{ child }} (DOB: {{ child_dob }})

The Petitioner respectfully requests:
1. Establish paternity.
2. Approve timesharing and parenting plan.
3. Order child support.
"""

@router.post("/")
def draft_petition(data: dict):
    try:
        doc = env.from_string(petition_template).render(**data)
        return {"status": "ok", "draft": doc}
    except Exception as e:
        return {"status": "degraded", "error": str(e)}
