import re

def get_response(user_input):
    # For helt enkle inputs
    responses = {
        "hei": "Hei! Hvordan kan jeg hjelpe deg i dag?",
        "hvordan har du det": "Jeg har det bra, takk for at du spør! Hvordan har du det?",
        "hva kan du gjøre": "Jeg kan hjelpe deg med å snakke om følelsene dine. Hva plager deg?",
        "takk": "Ingen årsak! Er det noe annet du vil snakke om?",
        "farvel": "Ha det bra! Ta vare på deg selv.",
        "jeg vet ikke": "Er det en grunn til at du ikke vet?",
        "er du intelligent?": "Hva tror du?"
    }
    
    for keyword in responses:
        if keyword in user_input.lower().strip():
            return responses[keyword]

    # Sjekker for dynamiske mønstre soom "Jeg føler meg X"
    match = re.search(r"jeg føler meg ((ikke )?\w+)", user_input.lower())
    if match:
        feeling = match.group(1)
        return f"Hvorfor føler du deg {feeling}?"
    
    match = re.search(r"alle mennesker er ((ikke )?\w+)", user_input.lower())
    if match:
        return f"Hvorfor er de {match.group(1)}?"

    match = re.search(r"jeg har ((((ikke)|(ingen)) )?\w+)", user_input.lower())
    if match:
        return f"Hvorfor har du {match.group(1)}?"

    # Standard respons hvis ingen treff
    return "Beklager, jeg forstår ikke helt. Kan du si det på en annen måte?"