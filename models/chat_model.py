from database.db import get_connection


class ChatModel:

    @staticmethod
    def save_chat(user_id, question, answer):

        conn = get_connection()
        cursor = conn.cursor()

        sql = """
        INSERT INTO chats
        (user_id, question, answer)
        VALUES (%s, %s, %s)
        """

        cursor.execute(
            sql,
            (user_id, question, answer)
        )

        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def get_history(user_id):

        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT *
            FROM chats
            WHERE user_id=%s
            ORDER BY id DESC
            LIMIT 50
            """,
            (user_id,)
        )

        result = cursor.fetchall()

        cursor.close()
        conn.close()

        return result