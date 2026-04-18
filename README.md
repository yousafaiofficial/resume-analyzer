# ⚡ ResumeAI — AI-Powered Resume Analyzer

A production-grade Resume Analyzer that matches your resume against any job title
or description using NLP and machine learning — built entirely with free, open-source tools.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-green)
![scikit--learn](https://img.shields.io/badge/scikit--learn-1.4-orange)
![License](https://img.shields.io/badge/License-MIT-purple)

---

## 🎯 Features

- 📄 **PDF Resume Parsing** — Extracts clean text from any resume PDF
- 💼 **Flexible Job Input** — Accepts either a job title OR full job description
- 🧠 **NLP Skill Extraction** — Identifies 500+ skills across 11 categories
- 📊 **Hybrid Scoring** — TF-IDF semantic similarity + skill overlap scoring
- ✅ **Matched Skills** — Shows what your resume already covers
- ❌ **Missing Skills** — Shows exactly what gaps to fill
- 🎨 **Clean Dark UI** — Professional interface with animated score ring

---

## 🏗️ Project Architecture
resume-analyzer/
├── app/
│   ├── init.py          # Flask app factory
│   ├── routes.py            # API endpoints
│   ├── analyzer/
│   │   ├── pdf_parser.py    # PDF text extraction
│   │   ├── skill_extractor.py  # NLP skill extraction
│   │   ├── scorer.py        # Hybrid scoring engine
│   │   └── job_skills_db.py # Skills taxonomy + job mappings
│   └── utils/
│       └── validators.py    # Input validation
├── static/                  # CSS + JS
├── templates/               # HTML frontend
├── tests/                   # Unit tests (14 tests)
├── config.py                # Configuration
└── run.py                   # Entry point

---

## ⚙️ Tech Stack

| Layer | Technology |
|---|---|
| PDF Parsing | pdfplumber |
| Skill Extraction | Regex + 500+ skill taxonomy |
| Similarity Scoring | scikit-learn TF-IDF + Cosine Similarity |
| Backend | Flask (Blueprint architecture) |
| Frontend | Vanilla HTML, CSS, JavaScript |
| Testing | pytest (14 unit tests) |

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/yousafaiofficial/resume-analyzer.git
cd resume-analyzer
```

### 2. Create virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
python run.py
```

### 5. Open in browser
http://127.0.0.1:5000


---

## 🧪 Running Tests

```bash
python -m pytest tests/ -v
```

Expected output: **14 tests passing**

---

## 📡 API Reference

### `POST /analyze`

Analyzes a resume against a job title or description.

**Request (multipart/form-data):**

| Field | Type | Required | Description |
|---|---|---|---|
| `resume` | File (PDF) | ✅ | Resume PDF file |
| `job_input` | String | ✅ | Job title or description |
| `input_type` | String | ✅ | `"title"` or `"description"` |

**Response:**
```json
{
  "success": true,
  "data": {
    "match_score": 72,
    "semantic_score": 68.5,
    "skill_score": 75.0,
    "resume_skills": ["python", "sql", "machine learning"],
    "required_skills": ["python", "sql", "machine learning", "docker"],
    "matched_skills": ["python", "sql", "machine learning"],
    "missing_skills": ["docker"]
  }
}
```

### `GET /health`

Returns server health status.

---

## 🔮 Future Improvements

- [ ] Support for DOCX resume format
- [ ] Resume improvement suggestions using LLMs
- [ ] User accounts and history tracking
- [ ] Job scraping integration (LinkedIn, Indeed)
- [ ] Resume rewriting recommendations

---

## 👩‍💻 Author

Built by **Muhammad Yousaf** — [GitHub](https://github.com/yousafaiofficial)

---

## 📄 License

MIT License — free to use and modify.
