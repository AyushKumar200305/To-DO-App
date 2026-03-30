from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone, timedelta
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

db = SQLAlchemy(app)


class Todo(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    desc = db.Column(db.String(500), nullable=False)
    date_created = db.Column(db.DateTime, default=lambda: datetime.now(timezone(timedelta(hours=5, minutes=30))))
   

    def __repr__(self):
        return f"<Todo {self.sno}: {self.title}>"


with app.app_context():
    db.create_all()


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        desc = request.form.get('desc', '').strip()
        if title and desc:
            todo = Todo(title=title, desc=desc)
            db.session.add(todo)
            db.session.commit()
            flash('Task added successfully!')
        return redirect(url_for('index'))

    allTodo = Todo.query.order_by(Todo.date_created.desc()).all()
    return render_template('index.html', allTodo=allTodo)


@app.route('/update/<int:sno>', methods=['GET', 'POST'])
def update(sno):
    todo = Todo.query.get_or_404(sno)
    if request.method == 'POST':
        todo.title = request.form.get('title', '').strip()
        todo.desc = request.form.get('desc', '').strip()
        db.session.commit()
        flash('Task updated!')
        return redirect(url_for('index'))
    return render_template('update.html', todo=todo)


@app.route('/delete/<int:sno>')
def delete(sno):
    todo = Todo.query.get_or_404(sno)
    db.session.delete(todo)
    db.session.commit()
    flash('Task deleted.')
    return redirect(url_for('index'))


@app.route('/about')
def about():
    return render_template('about.html')
@app.route('/search')
def search():
    q = request.args.get('q', '').strip()
    results = Todo.query.filter(
        Todo.title.ilike(f'%{q}%') | Todo.desc.ilike(f'%{q}%')
    ).all()
    return render_template('index.html', allTodo=results, query=q)


if __name__ == '__main__':
    app.run(debug=True)
