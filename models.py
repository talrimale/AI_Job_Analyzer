from pydantic import BaseModel, Field, field_validator
from typing import List, Any

class JobDetails(BaseModel):
    job_title: str = Field(description="The job title")
    required_education: str = Field(description="The required degree or field of study")
    experience_years: str = Field(description="Number of years of experience required")
    core_requirements: List[str] = Field(description="List of core skills and requirements")

    @field_validator('experience_years', mode='before')
    @classmethod
    def force_string(cls, v: Any) -> str:
        return str(v)