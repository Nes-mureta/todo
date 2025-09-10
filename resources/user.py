from flask_restful import Resource
from utils.parsers import user_register_parser
from utils.fields import user_fields
from models import User, db
from flask_restful import marshal_with

class UserRegisterResource(Resource):
    @marshal_with(user_fields)
    def post(self):
        """Register a new user"""
        args = user_register_parser.parse_args()
        
        # Check if user already exists
        if User.query.filter_by(username=args['username']).first():
            return {'message': 'Username already exists'}, 409
            
        if User.query.filter_by(email=args['email']).first():
            return {'message': 'Email already exists'}, 409
            
        user = User(username=args['username'], email=args['email'])
        user.set_password(args['password'])
        
        db.session.add(user)
        db.session.commit()
        
        return user, 201