> **Disclaimer:** This project aggregates publicly available clinical trials and research literature from ClinicalTrials.gov and OpenAlex for informational and educational purposes only. It does not provide medical advice, diagnosis, or treatment recommendations. Always consult a qualified healthcare provider regarding any medical condition or clinical trial.


## What This Project Does

This automated pipeline tracks emerging medical plasma research—including blood plasma therapies, apheresis, and cold atmospheric plasma treatments—without any manual upkeep. Every week, it pulls new peer-reviewed studies and active human clinical trials, uses AI to filter out unrelated physics noise and translate complex abstracts into plain English, and automatically publishes a clean, updated digest to GitHub Pages.
Requirements:   
An API key you put inside secrets
Need to utilize github actions
Patience for the weekly update

What each file does:

File 1: package.json
Tells GitHub's cloud runner which Node.js library to install (@google/genai) and enables modern ES module imports.


File 2: fetch_weekly.py
Queries ClinicalTrials.gov and OpenAlex for niche blood plasma, apheresis, and cold atmospheric plasma studies published in the past 7 days, removes duplicates, and saves them to weekly_raw.json.


File 3: curate_digest.js
Reads weekly_raw.json, uses Gemini to filter out non-medical physics papers, summarizes the top medical plasma breakthroughs, and generates index.html.


File 4: .github/workflows/weekly.yml
(Type .github/workflows/weekly.yml directly into the filename box—GitHub creates the nested folders automatically.)
Runs your Python and Node.js scripts every Sunday at 6:00 PM UTC (11:00 AM MST) and pushes the updated index.html to your repo.

## Who This Research Could Help

The studies and trials tracked by this tool focus on therapies being explored for several patient groups, including:

* **Autoimmune & Neurologic Patients:** Individuals managing conditions like myasthenia gravis, Guillain-Barré syndrome, multiple sclerosis, or autoimmune encephalitis who may benefit from therapeutic plasma exchange (TPE) to clear harmful antibodies.
* **Cancer Patients:** Patients with localized or treatment-resistant tumors where cold atmospheric plasma (CAP) and plasma-activated media are being studied as targeted, minimally invasive oncology treatments.
* **Chronic Wound & Infection Patients:** Individuals dealing with diabetic ulcers, severe burns, or antibiotic-resistant bacterial infections where cold plasma sterilization and tissue-regeneration therapies are being tested.
* **Orthopedic & Joint Injury Patients:** Patients recovering from tendon, ligament, or cartilage damage exploring platelet-rich plasma (PRP) and regenerative plasma-derived treatments.
* **Immunocompromised & Rare Disease Patients:** Individuals relying on plasma-derived biologics, immunoglobulins, or convalescent plasma to fight severe infections or rare immune deficiencies.





