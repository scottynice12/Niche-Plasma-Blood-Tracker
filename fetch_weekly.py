import json
from datetime import datetime, timedelta, timezone
import requests

# Calculate the data 7 days ago in YYYY-MM-DD format
today = datetime.now(timezone.utc).date()
late_week = (today - timedelta(days=7)).isoformat()

# Targeted niche plasma & apheresis keywords
KEYWORDS = [
    "cold atmospheric plasma",
    "plasma-activated medium",
    "therapeutic plasma exchange",
    "convalescent plasma",
    "platelet-rich plasma",
    "plasma-derived",
    "plasmapheresis",
]


def fetch_clinical_trials(keyword):
  """Pulls newly posted human trials from ClinicalTrials.gov API v2."""
  url = "https://clinicaltrials.gov"
  params = {
      "query.term": keyword,
      "filter.overallStatus": "RECRUITING,NOT_YET_RECRUITING",
      "filter.advanced": f"AREA[StudyFirstPostDate]RANGE[{last_week}, MAX]",
      "pageSize": 5,
      "format": "json",
  }
  response = requests.get(url, params=params, timeout=20)
  response.raise_for_status()
  studies = response.json().get("studies", [])
   results = []
  for study in studies:
    proto = study.get("protocolSection", {})
    ident = proto.get("identificationModule", {})
    desc = proto.get("descriptionModule", {})
    design = proto.get("designModule", {})

    nct_id = ident.get("nctId")
    results.append({
        "source": "ClinicalTrials.gov",
        "id": nct_id,
        "title": ident.get("briefTitle"),
        "stage": ", ".join(design.get("phases", ["Clinical Trial"])),
        "summary": desc.get("briefSummary", ""),
        "url": f"https://clinicaltrials.gov{nct_id}",
    })
  return results


def reconstruct_abstract(inverted_index):
  """Converts OpenAlex's word-position map back into readable sentences."""
  if not inverted_index:
    return ""
  words_with_pos = []
  for word, positions in inverted_index.items():
    for pos in positions:
      words_with_pos.append((pos, word))
  words_with_pos.sort()
  return " ".join(word for _, word in words_with_pos)


def fetch_openalex_works(keyword):
  """Pulls new peer-reviewed papers and preprints from OpenAlex."""
  url = "https://openalex.org"
  params = {
     "query.term": keyword,
      "filter.overallStatus": "RECRUITING,NOT_YET_RECRUITING",
      "filter.advanced": f"AREA[StudyFirstPostDate]RANGE[{last_week}, MAX]",
      "pageSize": 5,
      "format": "json",
  }
  response = requests.get(url, params=params, timeout=20)
  response.raise_for_status()
  studies = response.json().get("studies", [])

  results = []
  for study in studies:
    proto = study.get("protocolSection", {})
    ident = proto.get("identificationModule", {})
    desc = proto.get("descriptionModule", {})
    design = proto.get("designModule", {})

    nct_id = ident.get("nctId")
    results.append({
      "source": "ClinicalTrials.gov",
        "id": nct_id,
        "title": ident.get("briefTitle"),
        "stage": ", ".join(design.get("phases", ["Clinical Trial"])),
        "summary": desc.get("briefSummary", ""),
        "url": f"https://clinicaltrials.gov{nct_id}",
    })
  return results


def reconstruct_abstract(inverted_index):
  """Converts OpenAlex's word-position map back into readable sentences."""
  if not inverted_index:
    return ""
  words_with_pos = []
  for word, positions in inverted_index.items():
    for pos in positions:
      words_with_pos.append((pos, word))
  words_with_pos.sort()
  return " ".join(word for _, word in words_with_pos)
def fetch_openalex_works(keyword):
  """Pulls new peer-reviewed papers and preprints from OpenAlex."""
  url = "https://openalex.org"
  params = {
      "search": keyword,
      "filter": f"from_publication_date:{last_week},has_abstract:true",
      "per-page": 5,
      "mailto": "plasma-tracker@example.com",
  }
  response = requests.get(url, params=params, timeout=20)
  response.raise_for_status()
  works = response.json().get("results", [])

  results = []
  for work in works:
    work_id = work.get("id")
    results.append({
        "source": "OpenAlex",
        "id": work_id,
        "title": work.get("display_name"),
        "stage": "Research Paper / Preprint",
        "summary": reconstruct_abstract(work.get("abstract_inverted_index")),
        "url": work.get("doi") or work_id,
    })
  return results
  if __name__ == "__main__":
  all_items = []
  for kw in KEYWORDS:
    print(f"Searching for: {kw}...")
    all_items.extend(fetch_clinical_trials(kw))
    all_items.extend(fetch_openalex_works(kw))

  # Deduplicate records by unique ID
  unique_items = {item["id"]: item for item in all_items if item.get("id")}

  with open("weekly_raw.json", "w", encoding="utf-8") as f:
    json.dump(list(unique_items.values()), f, indent=2)

  print(f"Saved {len(unique_items)} unique records to weekly_raw.json.")


      
    
    
    
  
