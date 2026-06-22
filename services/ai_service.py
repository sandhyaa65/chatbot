import requests
import subprocess
import time
from functools import lru_cache


class AIService:

    OLLAMA_URL = "http://localhost:11434/api/generate"
    OLLAMA_HOST = "http://localhost:11434"
    MODEL_NAME = "tinyllama"

    @staticmethod
    def ensure_ollama_running():
        """
        Check if Ollama is running.
        If not, start it automatically.
        """

        try:
            requests.get(
                AIService.OLLAMA_HOST,
                timeout=2
            )
            print("Ollama is already running")
            return

        except requests.exceptions.RequestException:
            print("Ollama is not running. Starting Ollama...")

        try:
            subprocess.Popen(
                ["ollama", "serve"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )

            # Wait until Ollama is available
            for _ in range(20):

                try:
                    requests.get(
                        AIService.OLLAMA_HOST,
                        timeout=2
                    )

                    print("Ollama started successfully")
                    return

                except requests.exceptions.RequestException:
                    time.sleep(1)

            raise Exception("Ollama failed to start")

        except Exception as e:
            raise Exception(f"Unable to start Ollama: {str(e)}")

    @staticmethod
    @lru_cache(maxsize=200)
    def ask_ai(question):

        try:
            # Start Ollama if needed
            AIService.ensure_ollama_running()

            payload = {
                "model": AIService.MODEL_NAME,
                "prompt": question,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "num_predict": 200
                }
            }

            response = requests.post(
                AIService.OLLAMA_URL,
                json=payload,
                timeout=120
            )

            if response.status_code == 200:

                data = response.json()

                return data.get(
                    "response",
                    "No response generated."
                ).strip()

            return f"AI Error: {response.text}"

        except requests.exceptions.Timeout:
            return "AI request timed out."

        except requests.exceptions.ConnectionError:
            return "Could not connect to Ollama."

        except Exception as e:
            return f"AI Service Error: {str(e)}"