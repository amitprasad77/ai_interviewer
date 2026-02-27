from pydantic import BaseModel
from typing import List

class JDSchema(BaseModel):
    required_skills: List[str]
    preferred_skills: List[str]
    role_level: str
    domain: str
    model_config={
        "arbitrary_types_allowed" : True
    }