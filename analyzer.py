from langchain_groq import ChatGroq
from models import JobDetails
import json
import os

def analyze_job_description(job_text):
    # Enforce strict JSON output from Groq cloud server safely using environment variables
    llm = ChatGroq(
        model="llama-3.1-8b-instant", 
        groq_api_key=os.environ.get("GROQ_API_KEY"),
        temperature=0,
        model_kwargs={"response_format": {"type": "json_object"}}
    )
    
    prompt = f"""
    Extract ONLY these fields from the text:
    - job_title
    - required_education
    - experience_years
    - core_requirements (extract bullet points only)
    
    Text: {job_text[:3000]} 
    
    Return valid JSON format only.
    """
    
    response = llm.invoke(prompt)
    data = json.loads(response.content)
    return JobDetails(**data)