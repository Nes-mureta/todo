from flask_restful import fields

todo_fields = {
    'id': fields.Integer,
    'task': fields.String,
    'summary': fields.String,
    'completed': fields.Boolean,
    'created_at': fields.DateTime(dt_format='iso8601')
}

user_fields = {
    'id': fields.Integer,
    'username': fields.String,
    'email': fields.String
}