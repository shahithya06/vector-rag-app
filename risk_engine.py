import json

with open("data/standard_template.json") as f:
    template = json.load(f)

def assess_risk(clause_text, clause_type):
    standard = template.get(clause_type, "")

    if "unlimited liability" in clause_text.lower():
        return "High Risk", "Replace with capped liability clause."

    if "capped" in clause_text.lower():
        return "Low Risk", "Aligned with template."

    return "Medium Risk", "Review manually."