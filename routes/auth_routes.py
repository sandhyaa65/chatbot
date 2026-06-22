from flask_restx import Namespace, Resource, fields
from controllers.auth_controller import AuthController

auth_ns = Namespace("auth", description="Authentication APIs")

register_model = auth_ns.model("Register", {
    "username": fields.String(required=True),
    "email": fields.String(required=True),
    "password": fields.String(required=True)
})

login_model = auth_ns.model("Login", {
    "email": fields.String(required=True),
    "password": fields.String(required=True)
})


@auth_ns.route("/register")
class Register(Resource):

    @auth_ns.expect(register_model)
    def post(self):
        return AuthController.register()


@auth_ns.route("/login")
class Login(Resource):

    @auth_ns.expect(login_model)
    def post(self):
        return AuthController.login()


@auth_ns.route("/logout")
class Logout(Resource):

    def post(self):
        return AuthController.logout()