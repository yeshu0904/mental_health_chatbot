def get_response(user_input, mood):
    if mood == 'positive':
        return "I'm glad to hear you're feeling good. Keep it up! 😊"
    elif mood == 'negative':
        return "I'm really sorry you're feeling this way. Would you like to try a calming exercise or talk more?"
    else:
        return "I'm here to listen. Tell me more about how you're feeling."
