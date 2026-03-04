import sys
import json
from src.llm import generate_company_profile

def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <company_name>")
        sys.exit(1)
    company_name = sys.argv[1]
    try:
        profile = generate_company_profile(company_name)
    except ValueError as e:
        print(e)
        sys.exit(1)
    filepath = f"outputs/{company_name}.json"
    with open(filepath, "w") as f:
        json.dump(profile.model_dump(), f, indent=4)
    print(f"Profile saved to {filepath}")

if __name__ == "__main__":
    main()