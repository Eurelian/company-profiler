from openai import OpenAI, APIError
from src.prompts import prompt
from dotenv import load_dotenv
from src.models import CompanyProfile

load_dotenv()

client = OpenAI()

def generate_company_profile(company_name: str) -> CompanyProfile:
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=0.2,
            messages=[
                {"role": "system", "content": "You are an expert job market analyst."},
                {"role": "user", "content": prompt(company_name)}
        ]
    )
    except APIError as e:
        raise ValueError(f"API Error: {e}")

    print(response.choices[0].message.content)
    if response.choices[0].message.content is None:
        raise ValueError("No response from LLM")
    try:
        return CompanyProfile.model_validate_json(clean_json_response(response.choices[0].message.content))
    except Exception as e:
        raise ValueError(f"Invalid response from LLM: {e}")

def clean_json_response(json_str: str) -> str:
    return json_str.strip("```json\n\n\n```")