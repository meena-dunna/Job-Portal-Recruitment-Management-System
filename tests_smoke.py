"""Run with:  python tests_smoke.py   (uses a throwaway DB)"""
import os, tempfile
os.chdir(tempfile.mkdtemp())

from fastapi.testclient import TestClient
from app.main import app

with TestClient(app) as c:
    cand = c.post("/candidates", json={"full_name": "Asha Verma", "email": "asha@example.com",
                                       "location": "Delhi", "skills": ["Python", "SQL"]}).json()
    job = c.post("/jobs", json={"title": "Backend Engineer", "company": "Acme",
                                "description": "Build APIs", "location": "Delhi",
                                "required_skills": ["python", "fastapi"],
                                "min_salary": 10, "max_salary": 20}).json()

    resume = b"Asha Verma\nasha@example.com\n+91 98765 43210\n5 years experience with Python, FastAPI, Docker"
    r = c.post(f"/candidates/{cand['id']}/resume", files={"file": ("cv.txt", resume, "text/plain")})
    print("resume:", r.status_code, r.json()["parsed_skills"])

    app_ = c.post("/applications", json={"candidate_id": cand["id"], "job_id": job["id"]}).json()
    print("match score:", app_["match_score"])

    for st in ["SCREENING", "SHORTLISTED", "INTERVIEW", "SELECTED"]:
        r = c.patch(f"/applications/{app_['id']}/status", json={"to_status": st})
        assert r.status_code == 200, r.text
    bad = c.patch(f"/applications/{app_['id']}/status", json={"to_status": "REJECTED"})
    print("terminal guard:", bad.status_code, bad.json()["detail"])

    print("search:", c.get("/jobs", params={"q": "backend", "skill": "python"}).json()["total"])
    print("funnel:", c.get("/applications/funnel/summary").json())
    print("history entries:", len(c.get(f"/applications/{app_['id']}/history").json()))
