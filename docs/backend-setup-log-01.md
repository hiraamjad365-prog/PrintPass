# PrintPass — Backend Setup & Engineering Log (Day 1)

## 1. Project Overview & Tech Stack
* **Project:** PrintPass (Smart Campus Printing & Queue Management System)
* **Backend Framework:** Python 3.13 + Flask
* **Database:** MySQL (schema managed via `ERD.md` and MySQL Workbench)
* **Version Control & Hosting:** Git & GitHub (`https://github.com/hiraamjad365-prog/PrintPass`)

---

## 2. Final Repository & Folder Architecture
We separated backend logic, API contracts, and frontend assets so multiple team members can work in parallel without merge conflicts:

```text
F:\PrintPass\
├── backend\
│   ├── kiosk\              # Kiosk verification & print release logic
│   ├── routes\             # Flask Blueprints (auth, jobs, payments, admin)
│   ├── services\           # Core business logic (db.py, pricing, page counting)
│   ├── uploads\            # Temporary uploaded files (.gitkeep tracked; actual uploads ignored)
│   │   └── .gitkeep
│   └── app.py              # Main Flask application entry point
├── docs\
│   ├── api.md              # Shared REST API endpoint contract
│   └── backend-setup-log-01.md
├── static\
│   └── style.css           # Frontend stylesheet
├── templates\
│   └── index.html          # Frontend HTML template
├── .env                    # Local environment variables & DB credentials (gitignored)
├── .gitignore              # Rules preventing secrets, venv, and uploads from being committed
├── ERD.md                  # Entity-Relationship Diagram & database schema specification
└── README.md               # Project overview