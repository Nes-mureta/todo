from flask_restful import reqparse

# Todo parsers
todo_post_parser = reqparse.RequestParser()
todo_post_parser.add_argument('task', type=str, required=True, help='Task is required')
todo_post_parser.add_argument('summary', type=str, required=False)

todo_put_parser = reqparse.RequestParser()
todo_put_parser.add_argument('task', type=str, required=False)
todo_put_parser.add_argument('summary', type=str, required=False)
todo_put_parser.add_argument('completed', type=bool, required=False)

# User parsers
user_register_parser = reqparse.RequestParser()
user_register_parser.add_argument('username', type=str, required=True, help='Username is required')
user_register_parser.add_argument('email', type=str, required=True, help='Email is required')
user_register_parser.add_argument('password', type=str, required=True, help='Password is required')