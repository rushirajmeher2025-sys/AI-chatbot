def handle_error(err):
    return f"⚠️ An error occurred: {err}"

def handle_api_error(error):
    error_message = str(error)
    if "timeout" in error_message.lower():
        return handle_error(error_message, "timeout")
    elif "connection" in error_message.lower() or "network" in error_message.lower():
        return handle_error(error_message, "network")
    else:
        return handle_error(error_message, "api")
