from pydantic import BaseModel

from typing import Optional

class Developer(BaseModel):
    name: str
    experience: Optional[int] = None

class Project(BaseModel):
    title: str
    description:Optional[str] = None
    language : Optional[List[str]]=[]
    lead_Developer:Developer
