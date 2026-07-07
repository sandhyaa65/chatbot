from flask_restx import Namespace, Resource, fields
from controllers.chat_controller import ChatController

chat_ns = Namespace("chat", description="Chat APIs")

ask_model = chat_ns.model("AskQuestion", {
    "question": fields.String(required=True)
})


@chat_ns.route("/ask")
class AskQuestion(Resource):

    @chat_ns.doc(security="Bearer Auth")
    @chat_ns.expect(ask_model)
    def post(self):
        return ChatController.ask_question()


@chat_ns.route("/history")
class History(Resource):

    @chat_ns.doc(security="Bearer Auth")
    def get(self):
        return ChatController.get_chat_history()