import fs from "fs";
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });

async function buildWebsite() {
  const rawData = JSON.parse(fs.readFileSync("weekly_raw.json", "utf-8"));
  const todayStr = new Date().toLocaleDateString("en-US", {
    year: "numeric",
    month: "long",
    day: "numeric",
  });

  let cardsHtml = "";

  if (rawData.length === 0) {
    cardsHtml = `<p class="empty">No new plasma studies matched your keywords this week. Check back next Sunday!</p>`;
  } else {
    const prompt = `
You are a medical research analyst specializing in hematology, apheresis, and biomedical plasma therapies.
Review these clinical trials and research papers from the past 7 days.
IMPORTANT: Ignore any physics, astrophysics, or industrial electronics plasma papers. Select up to 8 of the most notable medical breakthroughs involving blood plasma, plasma exchange, PRP, or cold atmospheric plasma medicine.

Return ONLY raw HTML (no markdown backticks). For each selected item, output an <article class="card"> block using this exact structure:
<article class="card">
  <span class="badge">[Source] • [Category: e.g., Therapeutic Plasma Exchange, Cold Plasma Oncology, or PRP]</span>
  <h2><a href="[URL]" target="_blank" rel="noopener">[Clear, readable title]</a></h2>
  <p><strong>What it is:</strong> [1 plain-English sentence explaining the plasma therapy or mechanism]</p>
  <p><strong>Why it matters:</strong> [1 sentence explaining the condition targeted and key finding or trial goal]</p>
</article>

Raw data:
${JSON.stringify(rawData.slice(0, 25))}
`;

    const response = await ai.models.generateContent({
      model: "gemini-2.5-flash",
      contents: prompt,
    });

    cardsHtml = response.text.replace(/```html|```/g, "").trim();
  }

  const fullHtml = `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Weekly Niche Plasma Therapy Tracker</title>
  <style>
    body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: #0f172a; color: #e2e8f0; max-width: 800px; margin: 0 auto; padding: 2rem 1rem; line-height: 1.6; }
    header { border-bottom: 1px solid #334155; padding-bottom: 1rem; margin-bottom: 2rem; }
    h1 { margin: 0; color: #38bdf8; font-size: 1.8rem; }
    .meta { color: #94a3b8; font-size: 0.9rem; margin-top: 0.25rem; }
    .disclaimer { margin-top: 0.85rem; padding: 0.65rem 0.9rem; background: #1e293b; border-left: 3px solid #38bdf8; border-radius: 6px; color: #94a3b8; font-size: 0.82rem; line-height: 1.45; }
    .card { background: #1e293b; border: 1px solid #334155; border-radius: 10px; padding: 1.25rem; margin-bottom: 1.25rem; }
    .badge { display: inline-block; background: #0284c7; color: #fff; font-size: 0.75rem; font-weight: 600; padding: 0.2rem 0.6rem; border-radius: 999px; margin-bottom: 0.5rem; }
    h2 { margin: 0.25rem 0 0.75rem; font-size: 1.2rem; }
    h2 a { color: #f8fafc; text-decoration: none; }
    h2 a:hover { color: #38bdf8; text-decoration: underline; }
    p { margin: 0.4rem 0; color: #cbd5e1; font-size: 0.95rem; }
  </style>
</head>
<body>
  <header>
    <h1>Weekly Niche Plasma Therapy Tracker</h1>
    <div class="meta">Updated: ${todayStr} • Sources: ClinicalTrials.gov & OpenAlex</div>
    <div class="disclaimer">
      <strong>Disclaimer:</strong> This tracker aggregates publicly available clinical trials and research literature for informational and educational purposes only. It does not provide medical advice, diagnosis, or treatment recommendations. Always consult a qualified healthcare provider regarding any medical condition or clinical trial.
    </div>
  </header>
  <main>
    ${cardsHtml}
  </main>
</body>
</html>`;

  fs.writeFileSync("index.html", fullHtml, "utf-8");
  console.log("Successfully generated index.html!");
}

buildWebsite();
