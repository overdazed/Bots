from random import choice, randint

# placeholder
# which will take some user input of type str
# it will return a string later
def get_response(user_input: str) -> str:
    # Since we don't have any functionality just yet
    # Every time we try to call this function, 
    # we'll note that it hasn't been implemented just yet
    #raise NotImplementedError('Code is missing...')
    
    # make sure everything is lowercase, because python is case sensitiv
    lowered: str = user_input.lower()
    
    # if empty
    if lowered == '':
        return choice(['Sometimes I\'m alone..', 'hello...'])
    elif 'hallo' in lowered:
        return 'Oh hey, ich weiß alles, ich kann dir alles ermöglichen, sofern du der Muschel unbedingten Gehorsam leistest!\nMit einem \'?\' davor auch privat ;)'
    elif 'bye' in lowered:
        return 'See you!'
    elif 'magische Miesmuschel' in lowered:
        return 'Ja?'
    elif 'hahaha' in lowered or 'haha' in lowered: 
        return 'Hoer auf zu lachen'
    elif 'skills' in lowered: 
        return ('Schreib mir:\n"hallo",\n"bye",\n"zahl"\noder eine Frage mit \'??\' am\n:)')
    elif 'zahl' in lowered:
        return f'Deine Zahl: {randint(1,100)}'
    elif '?' in lowered[-1] and '?' in lowered[-2]:
        # else return this list of responses
        return choice([
            "Ja!",
            "Ja.",
            "Auf jeden Fall.",
            "Sicherlich.",
            "Ohne Zweifel.",
            "Ja definitiv!",
            "Sie können sich darauf verlassen.",
            "Frag später nochmal.",
            "Besser, jetzt nicht zu sagen.",
            "Kann das jetzt nicht vorhersagen.",
            "Frag doch einfach noch mal!",
            "Ich glaub eher nicht.",
            "Gar nichts.",
            "Keins von beiden.",
            "Nein.",
            "Nein!",
            "Frag mich was leichteres!",
            "Letzteres!",
            "Eines Tages vielleicht!",
            "Brother ewwww",
            "Kannst du dich wiederholen?"
            ])