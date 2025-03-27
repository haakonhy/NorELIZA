import re

def get_response(user_input):
    responses = {
        "hei": "Hei! Hvordan kan jeg hjelpe deg i dag?",
        "hvordan har du det": "Jeg har det bra, takk for at du spør! Hvordan har du det?",
        "hva kan du gjøre": "Jeg kan hjelpe deg med å snakke om følelsene dine. Hva plager deg?",
        "takk": "Ingen årsak! Er det noe annet du vil snakke om?",
        "farvel": "Ha det bra! Ta vare på deg selv."
    }

    # Check for exact matches in predefined responses
    for keyword in responses:
        if keyword in user_input.lower().strip():
            return responses[keyword]

    # Check for dynamic patterns like "Jeg føler meg X"
    match = re.search(r"jeg føler meg ((ikke )?\w+)", user_input.lower())
    if match:
        feeling = match.group(1)
        return f"Hvorfor føler du deg {feeling}?"
    match = re.search(r"alle mennesker er (\w+)", user_input.lower())
    if match:
        return f"Hvorfor er de {match.group(1)}"


    # Default response if no match is found
    return "Beklager, jeg forstår ikke helt. Kan du si det på en annen måte?"