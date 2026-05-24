from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'smarttask-secret-key-2024'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///smarttask.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'

# ─── Models ───────────────────────────────────────────────────────────────────

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    tasks = db.relationship('Task', backref='owner', lazy=True, cascade='all, delete-orphan')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, default='')
    priority = db.Column(db.String(20), default='medium')  # low, medium, high
    category = db.Column(db.String(50), default='General')
    status = db.Column(db.String(20), default='pending')  # pending, in-progress, done
    due_date = db.Column(db.String(20), default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ─── Routes ───────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm = request.form.get('confirm_password', '')

        if not username or not email or not password:
            flash('All fields are required.', 'error')
        elif password != confirm:
            flash('Passwords do not match.', 'error')
        elif User.query.filter_by(username=username).first():
            flash('Username already taken.', 'error')
        elif User.query.filter_by(email=email).first():
            flash('Email already registered.', 'error')
        else:
            user = User(username=username, email=email)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            flash('Account created! Please log in.', 'success')
            return redirect(url_for('login'))
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user, remember=True)
            return redirect(url_for('dashboard'))
        flash('Invalid username or password.', 'error')
    return render_template('login.html')


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))


@app.route('/dashboard')
@login_required
def dashboard():
    filter_status = request.args.get('status', 'all')
    filter_priority = request.args.get('priority', 'all')
    filter_category = request.args.get('category', 'all')

    query = Task.query.filter_by(user_id=current_user.id)
    if filter_status != 'all':
        query = query.filter_by(status=filter_status)
    if filter_priority != 'all':
        query = query.filter_by(priority=filter_priority)
    if filter_category != 'all':
        query = query.filter_by(category=filter_category)

    tasks = query.order_by(Task.created_at.desc()).all()
    all_tasks = Task.query.filter_by(user_id=current_user.id).all()

    stats = {
        'total': len(all_tasks),
        'pending': len([t for t in all_tasks if t.status == 'pending']),
        'in_progress': len([t for t in all_tasks if t.status == 'in-progress']),
        'done': len([t for t in all_tasks if t.status == 'done']),
        'high': len([t for t in all_tasks if t.priority == 'high']),
    }
    categories = list(set(t.category for t in all_tasks)) if all_tasks else []
    return render_template('dashboard.html', tasks=tasks, stats=stats,
                           categories=categories, filter_status=filter_status,
                           filter_priority=filter_priority, filter_category=filter_category)


@app.route('/task/add', methods=['POST'])
@login_required
def add_task():
    title = request.form.get('title', '').strip()
    if not title:
        flash('Task title is required.', 'error')
        return redirect(url_for('dashboard'))
    task = Task(
        title=title,
        description=request.form.get('description', ''),
        priority=request.form.get('priority', 'medium'),
        category=request.form.get('category', 'General'),
        due_date=request.form.get('due_date', ''),
        user_id=current_user.id
    )
    db.session.add(task)
    db.session.commit()
    flash('Task added!', 'success')
    return redirect(url_for('dashboard'))


@app.route('/task/update/<int:task_id>', methods=['POST'])
@login_required
def update_task(task_id):
    task = Task.query.get_or_404(task_id)
    if task.user_id != current_user.id:
        flash('Unauthorized.', 'error')
        return redirect(url_for('dashboard'))
    task.title = request.form.get('title', task.title)
    task.description = request.form.get('description', task.description)
    task.priority = request.form.get('priority', task.priority)
    task.category = request.form.get('category', task.category)
    task.status = request.form.get('status', task.status)
    task.due_date = request.form.get('due_date', task.due_date)
    db.session.commit()
    flash('Task updated!', 'success')
    return redirect(url_for('dashboard'))


@app.route('/task/status/<int:task_id>/<string:status>')
@login_required
def change_status(task_id, status):
    task = Task.query.get_or_404(task_id)
    if task.user_id == current_user.id:
        task.status = status
        db.session.commit()
    return redirect(url_for('dashboard'))


@app.route('/task/delete/<int:task_id>')
@login_required
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    if task.user_id == current_user.id:
        db.session.delete(task)
        db.session.commit()
        flash('Task deleted.', 'success')
    return redirect(url_for('dashboard'))


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
