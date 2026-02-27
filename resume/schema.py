from pydantic import BaseModel
from typing import List,Optional

class ResumeSchema(BaseModel):
    skills: List[str]
    education:List[str]
    projects: List[str]
    experience_level: str
    domains: List[str]
    achivements:List[str]
    certificates:List[str]
    papers:List[str]

    model_config ={
        "arbitrary_types_allowed":True
    }
