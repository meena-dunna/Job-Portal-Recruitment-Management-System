# HireFlow — Job Portal & Recruitment Management API

FastAPI + SQLite backend with a React/Vite frontend.

## Features in this version
- Candidate and recruiter account registration (select account type at sign-up).
- Password hashing, signed expiring bearer tokens, and role-based API permissions.
- Candidate profile page with full name, email, phone, location, summary, experience, fresher/current-company condition, and skills.
- Candidate data and application lists are scoped to the signed-in candidate. A candidate cannot view another candidate's applications or resume.
- Recruiters can post multiple jobs, view candidate profiles, upload resumes, and manage recruitment stages.
- Resume files can be viewed/downloaded by the owning candidate and by authenticated recruiters.
- Candidate creation no longer asks for a headline.
- Applications show job and candidate names instead of only IDs.
- Existing resume parser merges detected skills into the candidate's profile.

## Run on Windows
### Backend (Terminal 1)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs.

### Frontend (Terminal 2)
```powershell
cd jobportal_frontend
npm install
npm run dev
```
Open the Vite URL shown in the terminal, usually http://localhost:5173.

## Notes
- Public registration supports both Candidate and Recruiter roles. For a production application, recruiter registration should normally require invitation/admin approval; unrestricted recruiter self-registration is enabled here because it was explicitly requested.
- SQLite tables are created on startup. If using an older database created by a previous version, back up `jobportal.db` and remove it before the first run of this version if schema changes cause errors.
- Resume parsing is rule-based and only extracts skills present in the parser's skill bank.
- Set a strong `JOBPORTAL_SECRET_KEY` environment variable before any deployment beyond local testing.


## UI changes in this update
- Recruiter candidate table now provides a **View resume** action only; recruiter upload/replace controls are removed.
- Applying to a job opens a resume choice dialog: use the existing resume or upload a new one. A newly selected resume is saved to the candidate profile before the application is submitted.
- Job creation validation errors (including invalid salary ranges and negative numeric values) are shown inside the job form, in addition to API validation errors.
