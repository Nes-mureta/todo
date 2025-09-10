from . import db
from datetime import datetime

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    task = db.Column(db.String(200), nullable=False)
    summary = db.Column(db.String(500))
    completed = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'task': self.task,
            'summary': self.summary,
            'completed': self.completed,
            'created_at': self.created_at.isoformat()
        }
    
    def __repr__(self):
        return f'<Todo {self.task}>'