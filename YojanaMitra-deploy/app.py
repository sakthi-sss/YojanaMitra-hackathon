"""
YojanaMitra backend — MVP
Loads schemes.json, filters schemes against a user profile using simple
rule-based checks, then asks Claude to explain the matches in plain language.
"""

import os
import json
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import google.generativeai as genai

app = Flask(__name__)
CORS(app)  # kept for local testing flexibility; not needed once same-origin in deployment

# Load the scheme dataset once at startup
with open("schemes.json", "r") as f:
    SCHEME_DATA = json.load(f)["schemes"]

# Gemini client — reads GEMINI_API_KEY from environment
genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-flash-latest")


def matches_pm_kisan(profile):
    if profile.get("occupation") != "farmer":
        return False
    if not profile.get("owns_agricultural_land"):
        return False
    if profile.get("is_government_employee"):
        return False
    if profile.get("pays_income_tax"):
        return False
    return True


def matches_ayushman_bharat(profile):
    if profile.get("age", 0) >= 70:
        return True
    if profile.get("annual_income", 10**9) <= 250000:
        return True
    return False


def matches_pmay(profile):
    if profile.get("owns_pucca_house"):
        return False
    income = profile.get("annual_income", 10**9)
    return income <= 1800000  # covers up to MIG-II


def matches_pm_mudra(profile):
    age = profile.get("age", 0)
    if not (18 <= age <= 65):
        return False
    if profile.get("wants_business_loan") is False:
        return False
    return True


def matches_nsp_scholarships(profile):
    if not profile.get("is_student"):
        return False
    income = profile.get("annual_income", 10**9)
    return income <= 800000  # widest ceiling across NSP schemes


MATCHERS = {
    "pm_kisan": matches_pm_kisan,
    "ayushman_bharat": matches_ayushman_bharat,
    "pmay": matches_pmay,
    "pm_mudra": matches_pm_mudra,
    "nsp_scholarships": matches_nsp_scholarships,
}


def filter_schemes(profile):
    matched = []
    for scheme in SCHEME_DATA:
        matcher = MATCHERS.get(scheme["id"])
        if matcher and matcher(profile):
            matched.append(scheme)
    return matched


def explain_matches(profile, matched_schemes):
    if not matched_schemes:
        return "Based on what you've shared, none of the schemes in our current database seem to match — but eligibility rules vary and it's worth checking myscheme.gov.in directly."

    schemes_summary = json.dumps(matched_schemes, indent=2)
    prompt = f"""A user has the following profile:
{json.dumps(profile, indent=2)}

They appear to qualify for these government schemes based on rule-based filtering:
{schemes_summary}

For each scheme, write a short, plain-language explanation (2-3 sentences) of:
1. Why they likely qualify, in simple terms (no bureaucratic jargon)
2. What the benefit actually is
3. The concrete next step to apply

Keep the tone warm and encouraging, like a knowledgeable friend explaining this over chai, not a government notice. Do not repeat the raw JSON back. Format as a numbered list, one scheme per item."""

    response = model.generate_content(prompt)
    return response.text


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/match", methods=["POST"])
def match():
    profile = request.get_json()
    if not profile:
        return jsonify({"error": "No profile data provided"}), 400

    matched_schemes = filter_schemes(profile)
    explanation = explain_matches(profile, matched_schemes)

    return jsonify({
        "matched_scheme_ids": [s["id"] for s in matched_schemes],
        "matched_scheme_names": [s["name"] for s in matched_schemes],
        "explanation": explanation,
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "schemes_loaded": len(SCHEME_DATA)})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)
