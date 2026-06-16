from chatbot.nlp_utils import detect_intent, parse_entities
from chatbot.responses import get_reply
from chatbot.api_clients import handle_api_intent
from chatbot.error_handling import handle_error

def get_response(user_input):
    try:
        intent = detect_intent(user_input)
        if intent in ["weather", "news"]:  # Expand as you add more APIs
            entities = parse_entities(user_input, intent)
            result = handle_api_intent(intent, user_input, entities)
            return result
        else:
            return get_reply(intent)
    except Exception as e:
        return handle_error(str(e))
