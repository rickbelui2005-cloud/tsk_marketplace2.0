from flask import Blueprint, render_template, request, redirect
from models import db, Task
from flask_login import login_required, current_user

task_bp = Blueprint("tasks", __name__)

@task_bp.route("/dashboard")
@login_required
def dashboard():
    tasks = Task.query.all()
    return render_template("dashboard.html", tasks=tasks)

@task_bp.route("/create_task", methods=["POST"])
@login_required
def create_task():
    title = request.form["title"]
    description = request.form["description"]

    task = Task(title=title, description=description, user_id=current_user.id)
    db.session.add(task)
    db.session.commit()

    return redirect("/dashboard")