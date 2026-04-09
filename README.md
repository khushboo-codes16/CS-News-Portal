cat > README.md << 'EOF'
# CS News Portal — Dev Sanskriti Vishwavidyalaya

An official News Portal for the Department of Computer Science, built to manage and publish departmental activities, events, and announcements in a structured and professional manner.

---

## Live Demo
> Coming soon — deploying on Render

---

## Features

- Role-based access: Head of Department (Admin) and Content Moderator
- Content approval workflow: Submit → Review → Publish
- 7 event categories: Departmental Activities, Alumni Sessions, Industry Expert Talks, Workshops/Seminars, Collaborative Events, Competitions, Conferences
- Multi-image upload per post
- Edit and resubmit rejected posts
- Search functionality
- Animated homepage with DSVV branding
- Responsive design with professional gradient UI

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python, Flask |
| Database | MongoDB Atlas |
| Frontend | HTML, CSS, Bootstrap 5, Jinja2 |
| Auth | Flask-Login, Flask-Bcrypt |
| Hosting | Render (backend), MongoDB Atlas (DB) |

---

## Project Structure
news-portal/
├── app.py                  ← Flask entry point
├── config.py               ← Configuration & secrets
├── requirements.txt
├── models/
│   ├── user_model.py
│   └── post_model.py
├── routes/
│   ├── auth_routes.py
│   ├── admin_routes.py
│   ├── moderator_routes.py
│   └── public_routes.py
├── templates/              ← All HTML pages
├── static/
│   ├── css/style.css
│   ├── images/
│   └── uploads/
├── utils/
│   └── decorators.py
└── database/
└── db.py

---

## User Roles

| Role | Access |
|------|--------|
| Head of Department (Admin) | Full control — approve, reject, edit, delete, manage moderators |
| Content Moderator | Submit posts, edit own posts, resubmit rejected posts |
| Public | View all approved posts, search, browse by category |

---

## Approval Workflow
Moderator submits post
↓
Status: Pending
↓
HOD Reviews post
↓
Approve ──→ Published on Homepage
Reject  ──→ Moderator edits & resubmits

---

## Local Setup

### 1. Clone the repository
```bash
git clone https://github.com/khushboo-codes16/CS-News-Portal.git
cd CS-News-Portal
```

### 2. Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```
### 5. Run the application
```bash
python app.py
```

Open http://127.0.0.1:5000

---

## Default Admin Credentials
> Change these immediately after first login

- **Email:** admin@cs.edu
- **Password:** Admin@123

---

## Deployment

This project is configured for deployment on **Render**.

1. Push code to GitHub
2. Create a new Web Service on [render.com](https://render.com)
3. Connect your GitHub repository
4. Set environment variables (`SECRET_KEY`, `MONGO_URI`)
5. Build command: `pip install -r requirements.txt`
6. Start command: `gunicorn app:app`

---

## Developer

**Khushboo** — Department of Computer Science  
Dev Sanskriti Vishwavidyalaya

---

## License

This project is developed for academic and departmental use only.
EOF