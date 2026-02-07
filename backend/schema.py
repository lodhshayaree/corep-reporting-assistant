from pydantic import BaseModel

class CorepRequest(BaseModel):
    question: str
    scenario: str
