from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, EmailStr, Field

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

app = FastAPI(title="Selvarani V Portfolio API", version="1.2.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ContactMessage(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    subject: str = Field(..., min_length=2, max_length=150)
    message: str = Field(..., min_length=5, max_length=2000)


class StoredMessage(ContactMessage):
    id: int
    received_at: str


MESSAGES: List[StoredMessage] = []

PORTFOLIO_DATA = {
    "profile": {
        "name": "SELVARANI V",
        "monogram": "S",
        "tagline": "SOFTWARE DEVELOPER  |  WEB DEVELOPER  |  M.SC. CS",
        "location": "Ariyalur, Tamil Nadu",
        "phone": "+91 7871923363",
        "email": "selvaraniveerasamy249@gmail.com",
        "linkedin": "https://www.linkedin.com/in/selvarani-veerasamy-208944416",
        "github": "https://github.com/Selvaraniveera",
        "headline": "I build reliable web applications.",
        "objective": (
            "M.Sc. Computer Science student seeking an entry-level Software Developer / "
            "Web Developer role, where I can apply my skills in Python, SQL, PHP and web "
            "technologies to build reliable applications while continuing to learn and grow."
        ),
    },
    "pillars": [
        {
            "title": "PROGRAMMING",
            "detail": "Python, C, PHP",
            "icon": "code",
            "back_tag": "FLIP VIEW • CODING",
            "back_title": "Programming Foundation",
            "back_detail": "Writing clean scripts, structured logic, and backend routines using Python, C, and PHP.",
        },
        {
            "title": "WEB TECH",
            "detail": "HTML, CSS, JavaScript",
            "icon": "layout",
            "back_tag": "FLIP VIEW • FRONTEND",
            "back_title": "Responsive Web UI",
            "back_detail": "Crafting accessible layouts, responsive grids, and interactive browser experiences.",
        },
        {
            "title": "DATABASES",
            "detail": "SQL, MySQL",
            "icon": "database",
            "back_tag": "FLIP VIEW • DATA",
            "back_title": "Relational Databases",
            "back_detail": "Structuring tables, handling queries, and keeping application data organized with SQL & MySQL.",
        },
        {
            "title": "OFFICE & TOOLS",
            "detail": "MS Word, Excel, PowerPoint",
            "icon": "grid",
            "back_tag": "FLIP VIEW • PRODUCTIVITY",
            "back_title": "Documentation & Speed",
            "back_detail": "Prepared reports, sheets, and decks paired with 30 WPM English Typewriting certification.",
        },
    ],
    "dark_band": {
        "heading": "Building practical software & web solutions",
        "description_1": (
            "Focused on structured database design, clean web interfaces, and dependable "
            "application logic across academic and project work."
        ),
        "description_2": (
            "Combines analytical problem-solving, adaptability, and strong time management "
            "to deliver clear and organized results."
        ),
        "highlights": [
            {"label": "M.Sc. CS", "sub": "2025–2027"},
            {"label": "B.Sc. CS", "sub": "75.96%"},
            {"label": "PHP & MySQL", "sub": "Event System"},
            {"label": "Oracle Cloud", "sub": "Naan Mudhalvan"},
            {"label": "AI Trends", "sub": "ICTAI 2024"},
            {"label": "DSA", "sub": "2023"},
            {"label": "Python", "sub": "2022"},
            {"label": "Typewriting", "sub": "30 WPM"},
            {"label": "SQL / MySQL", "sub": "Databases"},
        ],
    },
    "quotes": [
        {
            "text": "Analytical Thinking and Problem-Solving paired with adaptability and continuous learning.",
            "author": "Core Competency — Selvarani V",
        },
        {
            "text": "Critical Thinking and Decision-Making combined with structured time and priority management.",
            "author": "Work Ethic — Selvarani V",
        },
        {
            "text": "Turning system requirements and database structure into simple, user-friendly web experiences.",
            "author": "Project Approach — Selvarani V",
        },
    ],
    "items": [
        {
            "id": "proj-event-system",
            "category": "PROJECTS",
            "title": "Online Event Management System",
            "meta": "PHP, MySQL",
            "summary": (
                "Developed a web-based event management system using PHP and MySQL. "
                "Analysed system requirements, designed the database structure, and built "
                "a user-friendly interface to make event management simple and efficient."
            ),
            "back_note": "Built with PHP & MySQL: requirement analysis, relational database design, and clean event management UI.",
        },
        {
            "id": "edu-msc",
            "category": "EDUCATION",
            "title": "M.Sc. Computer Science (Pursuing)",
            "meta": "2025–2027 • Shrimati Indira Gandhi College, Tiruchirappalli",
            "summary": "Affiliated with Bharathidasan University. Advancing graduate coursework in computer science and software development.",
            "back_note": "Pursuing M.Sc. Computer Science (2025–2027) at Shrimati Indira Gandhi College, Bharathidasan University.",
        },
        {
            "id": "edu-bsc",
            "category": "EDUCATION",
            "title": "B.Sc. Computer Science",
            "meta": "2022–2025 • 75.96%",
            "summary": "Shrimati Indira Gandhi College, Tiruchirappalli (Bharathidasan University).",
            "back_note": "Completed B.Sc. Computer Science (2022–2025) with 75.96% at Shrimati Indira Gandhi College.",
        },
        {
            "id": "edu-hsc-sslc",
            "category": "EDUCATION",
            "title": "HSC (69.16%) & SSLC (87.8%)",
            "meta": "2022 & 2020 • Swami Girls Matriculation Higher Secondary School",
            "summary": "Completed higher secondary and secondary school education with strong academic foundations.",
            "back_note": "Swami Girls Matriculation Higher Secondary School — HSC: 69.16% (2022), SSLC: 87.8% (2020).",
        },
        {
            "id": "cert-oracle-cloud",
            "category": "CERTIFICATIONS",
            "title": "Naan Mudhalvan - Oracle Cloud Architecture",
            "meta": "2024",
            "summary": "Completed Oracle Cloud Architecture training under the Naan Mudhalvan initiative.",
            "back_note": "2024 Naan Mudhalvan certification in Oracle Cloud Architecture.",
        },
        {
            "id": "cert-coding-cloud",
            "category": "CERTIFICATIONS",
            "title": "Fundamentals of Coding and Cloud",
            "meta": "2024",
            "summary": "Certification covering core coding fundamentals and cloud computing concepts.",
            "back_note": "2024 certification in Fundamentals of Coding and Cloud.",
        },
        {
            "id": "cert-ai-trends",
            "category": "CERTIFICATIONS",
            "title": "Trends in Artificial Intelligence (ICTAI)",
            "meta": "2024",
            "summary": "Certification exploring current trends and applications in Artificial Intelligence.",
            "back_note": "2024 ICTAI certification covering Trends in Artificial Intelligence.",
        },
        {
            "id": "cert-dsa-python",
            "category": "CERTIFICATIONS",
            "title": "Data Structures & Algorithms (2023) & Intro to Python (2022)",
            "meta": "2022–2023",
            "summary": "Built algorithmic problem-solving foundations and introductory Python programming skills.",
            "back_note": "Certifications in Data Structures and Algorithms (2023) and Introduction to Python Programming (2022).",
        },
        {
            "id": "ach-typewriting",
            "category": "ACHIEVEMENTS",
            "title": "Junior Grade Typewriting (English) — 30 WPM",
            "meta": "February 2024 • Second Class",
            "summary": "Awarded by the Government of Tamil Nadu (Second Class, 30 WPM).",
            "back_note": "Government of Tamil Nadu — Junior Grade Typewriting (English), 30 WPM, Second Class (Feb 2024).",
        },
    ],
}


@app.get("/api/health")
def health_check():
    return {"status": "ok", "timestamp": datetime.now(timezone.utc).isoformat()}


@app.get("/api/portfolio")
def get_portfolio(category: Optional[str] = None):
    data = dict(PORTFOLIO_DATA)
    if category and category.upper() != "ALL":
        cat_upper = category.upper()
        data["items"] = [item for item in PORTFOLIO_DATA["items"] if item["category"] == cat_upper]
    return data


@app.post("/api/contact", response_model=StoredMessage, status_code=201)
def submit_contact(payload: ContactMessage):
    record = StoredMessage(
        id=len(MESSAGES) + 1,
        name=payload.name.strip(),
        email=payload.email,
        subject=payload.subject.strip(),
        message=payload.message.strip(),
        received_at=datetime.now(timezone.utc).isoformat(),
    )
    MESSAGES.append(record)
    return record


@app.get("/api/messages", response_model=List[StoredMessage])
def list_messages():
    return MESSAGES


app.mount("/", StaticFiles(directory=str(FRONTEND_DIR), html=True), name="frontend")


@app.get("/{full_path:path}")
def serve_spa(full_path: str):
    index_file = FRONTEND_DIR / "index.html"
    if index_file.exists():
        return FileResponse(index_file)
    raise HTTPException(status_code=404, detail="Not Found")