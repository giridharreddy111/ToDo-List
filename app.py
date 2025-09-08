from inspect import ismethod
import os
from flask import Flask ,render_template, url_for,request,redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
db=SQLAlchemy(app)
class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200), nullable=False)
    completed = db.Column(db.Integer, default=0)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return'<Task %r>'% self.id    


@app.route('/',methods=['GET','POST'])
def index():
    if request.method=='POST':
        Task_content=request.form['content']
        new_task=Todo(content=Task_content)
        try:
            db.session.add(new_task)
            db.session.commit()
            return redirect('/')
        except:
            return 'there was an isuue'
    else:
        Tasks=Todo.query.order_by(Todo.date_created).all()
        return render_template('index.html',Tasks=Tasks)
@app.route('/delete/<int:id>')
def delete(id):
    Task_to_delete=Todo.query.get_or_404(id)
    try:
        db.session.delete(Task_to_delete)
        db.session.commit()
        return redirect('/')
    except:
        return 'there is some problem in deletion!'
@app.route('/update/<int:id>')
@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):
    Task = Todo.query.get_or_404(id)
    if request.method == 'POST':
        Task.content = request.form['content']
        try:
            db.session.commit()
            return redirect('/')
        except:
            return 'there was an issue in updating the task!'
    else:
        return render_template('update.html', Task=Task)
   
if __name__ == "__main__":
    with app.app_context():
        print("Current working directory:", os.getcwd())  
        db.create_all()
        print("Database created!")
    app.run(debug=True)



          