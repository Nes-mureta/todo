from flask import Flask
from flask_restful import Api
from flask_cors import CORS
from config import DevelopmentConfig
from models import db
from resources.todo import TodoListResource, TodoResource
from resources.user import UserRegisterResource


def create_app():
    app = Flask(__name__)
    app.config.from_object(DevelopmentConfig)
    
    # Initialize extensions
    db.init_app(app)
    api = Api(app)
    CORS(app)
    
    # Create tables
    with app.app_context():
        db.create_all()
    
    # Add resources
    api.add_resource(TodoListResource, '/api/todos')
    api.add_resource(TodoResource, '/api/todos/<int:todo_id>')
    api.add_resource(UserRegisterResource, '/api/register')
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)