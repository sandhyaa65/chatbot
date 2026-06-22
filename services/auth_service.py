from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token
from models.user_model import AuthModel


class AuthService:

    @staticmethod
    def register(username, email, password):
        existing_user = AuthModel.get_user_by_email(email)

        if existing_user:
            return {
                "status": False,
                "message": "Email already exists"
            }

        hashed_password = generate_password_hash(password)

        AuthModel.create_user(
            username,
            email,
            hashed_password
        )

        return {
            "status": True,
            "message": "Registration successful"
        }

    @staticmethod
    def login(email, password):
        user = AuthModel.get_user_by_email(email)

        if not user:
            return {
                "status": False,
                "message": "Invalid email or password"
            }

        if not check_password_hash(user["password"], password):
            return {
                "status": False,
                "message": "Invalid email or password"
            }

        access_token = create_access_token(identity=str(user["id"]))

        return {
            "status": True,
            "message": "Login successful",
            "access_token": access_token,
            "user": {
                "id": user["id"],
                "username": user["username"],
                "email": user["email"]
            }
        }