from flask_restful import Resource, abort
from flask import request
from utils.parsers import todo_post_parser, todo_put_parser
from utils.fields import todo_fields
from models import Todo, db
from flask_restful import marshal_with

class TodoListResource(Resource):
    @marshal_with(todo_fields)
    def get(self):
        """Get all todos"""
        todos = Todo.query.all()
        return todos
    
    @marshal_with(todo_fields)
    def post(self):
        """Create a new todo"""
        args = todo_post_parser.parse_args()
        todo = Todo(task=args['task'], summary=args.get('summary'))
        db.session.add(todo)
        db.session.commit()
        return todo, 201

class TodoResource(Resource):
    @marshal_with(todo_fields)
    def get(self, todo_id):
        """Get a specific todo"""
        todo = Todo.query.get_or_404(todo_id)
        return todo
    
    @marshal_with(todo_fields)
    def put(self, todo_id):
        """Update a todo"""
        todo = Todo.query.get_or_404(todo_id)
        args = todo_put_parser.parse_args()
        
        if 'task' in args and args['task'] is not None:
            todo.task = args['task']
        if 'summary' in args:
            todo.summary = args['summary']
        if 'completed' in args:
            todo.completed = args['completed']
            
        db.session.commit()
        return todo
    
    def delete(self, todo_id):
        """Delete a todo"""
        todo = Todo.query.get_or_404(todo_id)
        db.session.delete(todo)
        db.session.commit()
        return '', 204