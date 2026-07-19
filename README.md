# YojanaMitra — AI-Powered Government Scheme Navigator

**Live demo:** https://yojanamitra-hackathon.onrender.com
*(Free-tier hosting — the app may take 30-60 seconds to wake up if it's been inactive.)*

Built for Idea2Impact 2026 Online Hackathon — Theme: Sustainability & Social Impact

## The Problem

Millions of eligible Indians miss out on government welfare schemes (PM-Kisan, Ayushman Bharat, PMAY, scholarships, MSME loans, etc.) simply because they don't know which schemes apply to them, or find the eligibility language too confusing to act on.

## The Solution

YojanaMitra asks a user a short set of plain-language questions about themselves, filters a curated dataset of real scheme eligibility rules against their profile, and uses the Gemini API to generate a warm, personalized explanation of what they qualify for and how to apply — in plain language, not bureaucratic notices.

## Tech Stack

- **Backend:** Python, Flask, Gunicorn
- **Frontend:** HTML, CSS, vanilla JavaScript
- **AI:** Google Gemini API (`gemini-flash-latest`)
- **Data:** Curated JSON dataset of scheme eligibility rules
- **Deployment:** Render

## Project Structure

```
YojanaMitra-deploy/
├── app.py                  # Flask backend — filtering logic + Gemini API call
├── schemes.json            # Curated eligibility rules for 5 major schemes
├── requirements.txt        # Python dependencies
├── Procfile                # Tells Render how to start the app
├── .gitignore
└── templates/
    └── index.html          # Frontend form + results display
```

## Running Locally

1. **Clone the repo**
   ```
   git clone https://github.com/sakthi-sss/YojanaMitra-hackathon.git
   cd YojanaMitra-hackathon/YojanaMitra-deploy
   ```

2. **Create and activate a virtual environment**
   ```
   python -m venv venv
   venv\Scripts\activate       # Windows
   source venv/bin/activate    # Mac/Linux
   ```

3. **Install dependencies**
   ```
   pip install -r requirements.txt
   ```

4. **Get a free Gemini API key**
   Visit [aistudio.google.com/apikey](https://aistudio.google.com/apikey), sign in, and create a key.

5. **Set the API key**
   ```
   set GEMINI_API_KEY=your-key-here        # Windows
   export GEMINI_API_KEY=your-key-here     # Mac/Linux
   ```

6. **Run the app**
   ```
   python app.py
   ```
   Visit `http://127.0.0.1:5000` in your browser.

## Schemes Currently Covered

- PM-Kisan Samman Nidhi
- Ayushman Bharat (PM-JAY)
- Pradhan Mantri Awas Yojana (PMAY)
- PM Mudra Yojana (PMMY)
- National Scholarship Portal (NSP) schemes

*Eligibility rules are simplified for demo purposes based on July 2026 information. Users should verify final eligibility on official government portals before applying.*
