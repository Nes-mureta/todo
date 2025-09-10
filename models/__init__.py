from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Import models to make them available
from .todo import Todo
from .user import User