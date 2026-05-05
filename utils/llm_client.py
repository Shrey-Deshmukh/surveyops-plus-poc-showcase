from google import genai
from dotenv import load_dotenv


def getLLMClient(model_provider: str) -> genai.Client:
    load_dotenv()

    match model_provider:
        case "google":
            client = genai.Client()
        case _:
            raise Exception("[Error]: Unknown LLM provider name, cannot fetch client")

    return client
