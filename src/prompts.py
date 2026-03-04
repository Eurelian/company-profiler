def prompt(company_name: str) -> str:
    return f"""Generate a comprehensive company profile for {company_name}.
    For known_tech_stack, return a list of specific tehcnologies like Java, Python, AWS, Azure, etc. .
    Return the response as a structured JSON:
    {{
        "company_name": "joe",
        "industry": "pharma",
        "estimated_size": 100,
        "known_tech_stack": ["python", "aws"],
        "current_hiring_trends": ["python developer"]
    }}
    """