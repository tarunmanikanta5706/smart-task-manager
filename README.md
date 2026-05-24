# ⚡ SmartTask — Full-Stack Task Manager

A **full-stack web application** built with Python (Flask), SQLite, HTML, CSS, and JavaScript featuring user authentication, task management with priorities, categories, and real-time filtering.

## 🚀 Features

- 🔐 **User Authentication** — Register, Login, Logout with hashed passwords
- ✅ **Task CRUD** — Create, Read, Update, Delete tasks
- 🎯 **Priority Levels** — High, Medium, Low with color coding
- 🗂️ **Categories** — Organize tasks by custom categories
- 📊 **Dashboard Stats** — Live counts of task statuses
- 🔍 **Filters** — Filter by status and priority
- 📅 **Due Dates** — Set and track deadlines
- 💾 **SQLite Database** — Persistent storage with SQLAlchemy ORM
- 🎨 **Premium Dark UI** — Modern glassmorphism design

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Flask |
| Database | SQLite + SQLAlchemy ORM |
| Auth | Flask-Login, Werkzeug password hashing |
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| UI | Custom dark theme with CSS animations |

## ⚙️ Setup & Run

```bash
# 1. Clone the repo
git clone https://github.com/tarunmanikanta5706/smart-task-manager.git
cd smart-task-manager

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python app.py

# 5. Open browser
# http://localhost:5000
```

## 📁 Project Structure

```
smart-task-manager/
├── app.py              # Flask app, routes, models
├── requirements.txt    # Dependencies
├── templates/
│   ├── base.html       # Base layout with navbar
│   ├── index.html      # Landing page
│   ├── login.html      # Login form
│   ├── register.html   # Registration form
│   └── dashboard.html  # Main task dashboard
└── static/
    ├── css/style.css   # Premium dark UI styles
    └── js/main.js      # Interactive JS (modals, flash)
```

## 👤 Author

**Tarun Manikanta** — [GitHub](https://github.com/tarunmanikanta5706)
