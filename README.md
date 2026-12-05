# ⚡ SEO Sitemap, Broken Link & Meta Schema Auditor Pro

> Audit any website or landing page for broken links, canonical tags, JSON-LD schemas, and response latency in seconds.

---

## 🎯 Use Cases
- **SEO Agencies:** Run weekly health checks across client sites.
- **E-Commerce Teams:** Catch 404 checkout or product links before losing ad spend.
- **SaaS Founders:** Verify meta titles, descriptions, and structured data.

---

## 📥 Example Input (`INPUT.json`)
```json
{
  "startUrls": ["https://edgeandpower-alt.github.io/smart-calc-hub/"],
  "maxLinksPerPage": 25
}
```

---

## 📤 Example Output (`Dataset JSON / CSV / Excel`)
```json
{
  "url": "https://example.com/",
  "http_status": 200,
  "response_ms": 142.3,
  "title": "Example Site",
  "json_ld_schemas_found": 2,
  "broken_links_count": 0,
  "seo_health_score": 100
}
```

---

## 🛠️ How to Run
1. Click **Try for free** / **Start**.
2. Enter your target URL or keyword in the visual input form.
3. Export your structured dataset as **JSON, CSV, or Excel**.
