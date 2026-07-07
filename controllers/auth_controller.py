from flask import request
from flask_jwt_extended import jwt_required
from services.auth_service import AuthService


class AuthController:

    @staticmethod
    def register():
        data = request.get_json()

        if not data:
            return {
                "status": False,
                "message": "Request body must be JSON"
            }, 400

        username = data.get("username")
        email = data.get("email")
        password = data.get("password")

        if not username or not email or not password:
            return {
                "status": False,
                "message": "username, email and password are required"
            }, 400

        result = AuthService.register(
            username,
            email,
            password
        )

        if result["status"]:
            return result, 201

        return result, 400

    @staticmethod
    def login():
        data = request.get_json()

        if not data:
            return {
                "status": False,
                "message": "Request body must be JSON"
            }, 400

        email = data.get("email")
        password = data.get("password")

        if not email or not password:
            return {
                "status": False,
                "message": "email and password are required"
            }, 400

        result = AuthService.login(email, password)

        if result["status"]:
            return result, 200

        return result, 401
    
    @staticmethod
    @jwt_required()
    def logout():
        return {
            "status": True,
            "message": "Logout successful"
        }, 200