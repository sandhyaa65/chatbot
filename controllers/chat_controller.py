from flask import request
from flask_jwt_extended import jwt_required, get_jwt_identity
from services.ai_service import AIService
from models.chat_model import ChatModel


class ChatController:

    @staticmethod
    @jwt_required()
    def ask_question():

        data = request.get_json()

        if not data:
            return {
                "status": False,
                "message": "Request body must be JSON"
            }, 400

        question = data.get("question")

        if not question:
            return {
                "status": False,
                "message": "question is required"
            }, 400

        user_id = int(get_jwt_identity())

        answer = AIService.ask_ai(question)

        ChatModel.save_chat(
            user_id=user_id,
            question=question,
            answer=answer
        )

        return {
            "status": True,
            "user_id": user_id,
            "question": question,
            "answer": answer
        }, 200

    @staticmethod
    @jwt_required()
    def get_chat_history():
        user_id = int(get_jwt_identity())
        history = ChatModel.get_history(user_id)   # <-- fixed here

        return {
            "status": True,
            "user_id": user_id,
            "history": history
        }, 200