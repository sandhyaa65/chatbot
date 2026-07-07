from flask_restx import Api

authorizations = {
    "Bearer Auth": {
        "type": "apiKey",
        "in": "header",
        "name": "Authorization",
        "description": "Enter: Bearer <JWT Token>"
    }
}

api = Api(
    title="Custom Chatbot",
    version="1.0",
    doc="/swagger",
    authorizations=authorizations,
    security="Bearer Auth"
)