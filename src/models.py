from pydantic import BaseModel

class CompanyProfile(BaseModel):
    company_name: str
    industry: str
    estimated_size: int
    known_tech_stack: list[str]
    current_hiring_trends: list[str]