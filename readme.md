# Medical Plasma Research Tracker

An automated pipeline that tracks emerging medical plasma research—including blood plasma therapies, apheresis, and cold atmospheric plasma treatments—without any manual upkeep. 

Every week, it pulls new peer-reviewed studies and active human clinical trials, uses AI to filter out unrelated physics noise and translate complex abstracts into plain English, and automatically publishes a clean, updated digest to GitHub Pages.

## Who This Research Could Help
The studies and trials tracked by this tool focus on therapies being explored for several patient groups:
* **Autoimmune & Neurologic Patients:** Individuals managing conditions like myasthenia gravis, Guillain-Barré syndrome, multiple sclerosis, or autoimmune encephalitis who may benefit from therapeutic plasma exchange (TPE) to clear harmful antibodies.
* **Cancer Patients:** Patients with localized or treatment-resistant tumors where cold atmospheric plasma (CAP) and plasma-activated media are being studied as targeted, minimally invasive oncology treatments.
* **Chronic Wound & Infection Patients:** Individuals dealing with diabetic ulcers, severe burns, or antibiotic-resistant bacterial infections where cold plasma sterilization and tissue-regeneration therapies are being tested.
* **Orthopedic & Joint Injury Patients:** Patients recovering from tendon, ligament, or cartilage damage exploring platelet-rich plasma (PRP) and regenerative plasma-derived treatments.
* **Immunocompromised & Rare Disease Patients:** Individuals relying on plasma-derived biologics, immunoglobulins, or convalescent plasma to fight severe infections or rare immune deficiencies.

## How the Files Work
* **`package.json`:** Tells GitHub's cloud runner which Node.js library to install (`@google/genai`) and enables modern ES module imports.
* **`fetch_weekly.py`:** Queries ClinicalTrials.gov and OpenAlex for niche blood plasma, apheresis, and cold atmospheric plasma studies published in the past 7 days, removes duplicates, and saves them to `weekly_raw.json`.
* **`curate_digest.js`:** Reads `weekly_raw.json`, uses Gemini to filter out non-medical physics papers, summarizes the top medical plasma breakthroughs, and generates `index.html`.
* **`.github/workflows/weekly.yml`:** Runs your Python and Node.js scripts every Sunday at 6:00 PM UTC (11:00 AM MST) and pushes the updated `index.html` to your repository. *(Tip: Type `.github/workflows/weekly.yml` directly into GitHub's filename box and it will create the nested folders automatically.)*

## Requirements & Setup
1. **API Key:** Add your Gemini API key inside your repository's **Settings > Secrets and variables > Actions** (e.g., as `GEMINI_API_KEY`).
2. **GitHub Actions & Pages:** Enable Actions write permissions so the workflow can commit `index.html`, and set GitHub Pages to deploy from your `main` branch.
3. **Patience:** Wait for the scheduled Sunday run—or trigger the workflow manually from the **Actions** tab to generate your first digest immediately.

## Disclaimer
* **Not Medical Advice:** The summaries, studies, and clinical trials surfaced by this tool are for informational and educational purposes only. They do not constitute medical advice, diagnosis, or treatment recommendations. Always consult a qualified healthcare professional before making decisions about medical conditions or clinical trials.
* **AI-Generated Summaries:** This pipeline uses Google Gemini to filter articles and translate technical abstracts into plain English. Automated summaries may occasionally omit nuances or misinterpret complex clinical data—always refer to the original linked peer-reviewed publication or ClinicalTrials.gov entry for complete, verified details.
