from flask_restx import Api

authorizations = {
    "Bearer": {
        "type": "apiKey",
        "in": "header",
        "name": "Authorization"
    }
}

api = Api(
    title="Custom Chatbot",
    version="1.0",
    doc="/swagger",
    authorizations=authorizations,
    security="Bearer"
)