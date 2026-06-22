from functools import wraps
from flask import jsonify
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity


def auth_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        try:
            verify_jwt_in_request()  # checks token from Authorization header
            user_id = get_jwt_identity()
        except Exception as e:
            return jsonify({
                "status": False,
                "message": "Unauthorized",
                "error": str(e)
            }), 401

        return fn(user_id, *args, **kwargs)

    return wrapper