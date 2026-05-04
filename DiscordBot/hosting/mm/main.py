from typing import Final
# code is much more save with the static type checking

import os 
from dotenv import load_dotenv
from discord import Intents, Client, Message
from responses import get_response
from keep_alive import keep_alive


# Step 1: Load our TOKEN from somewhere safe

# loads our .env file
load_dotenv()

# create a constant
# will be a Final of type str
# pass in the key 
TOKEN: Final[str] = os.getenv('DISCORD_TOKEN')

# to see if it works or not
# 'Run Python File in Terminal'
#print(TOKEN)


# Step 2: Bot Setup
# activate the intents

# create a variable calles 'intents' of type Intents
intents: Intents = Intents.default()

# NOQA = No Quality Assurance
intents.message_content = True #NOQA

client: Client = Client(intents=intents)


# Step 3: Message Functionality

# message of type 'Message'
# user_message of type 'str'
# this will return 'None', because it's only meant to execute Code
async def send_message(message: Message, user_message: str) -> None:
    # 1. check if there is a user message, if no intense not handled correctly, do not respond
    if not user_message:
        print('(Message was empty, because intents were not enabled probably)')
        return
    
    # other way:
    # is_private = user_message[0] = '?'
    # if is_private():
    #   user_message = user_message[1:]
    
    # otherwise continue with the function
    # check weather the user message at the index of '0' is equal to a '?'
    # maybe we want our bot to respond to us in privat
    # I want to provide the users a way to message the bot, so that it messages them back personally to their private inbox  
    # it will return boolean - true or false
    # walrus operator: it will automatically assign it to the variable 'is_private'
    if is_private := user_message[0] == '?':
        # if there is a questionmark
        # user_message starts at index '1' onwards - slice it, so it will not include '?'
        user_message = user_message[1:]
    
    # try to get the response
    try:
        #response of type string = get_response and insert the user_message
        response: str = get_response(user_message)
        # send a message
        # we want to send that response, when is_private is set to True to the author
        # otherwise back to current channel
        await message.author.send(response) if is_private else await message.channel.send(response)
    # except whatever exception accurs
    # Best practice would be to be as specific as possible with the Exceptions
    except Exception as e:
        # print Error Message
        # instead of using print, it's better to use some propper logging
        print(e)
        
        

# Step 4: Handling the startup for our bot
# so every time our bot goes online, we can handle that event and display it in the console,
# so we know that our bot is actually running 
@client.event
async def on_ready() -> None:
    print(f'{client.user} is now running!')
    
# Step 5: Handle incoming messages
@client.event
# takes a message of type 'Message'
async def on_message(message: Message) -> None:
    # make sure the bot doesn't endlessly respond to itself
    if message.author == client.user:
        # don't respond to that or you get an endless loop
        return
    
    # who is currently speaking
    username: str = str(message.author)
    # the message 
    user_message: str = message.content
    # channel
    channel: str = str(message.channel)
    
    # create logging information
    print(f'[{channel}] {username}: "{user_message}"')
    # send the message
    await send_message(message, user_message)
    

keep_alive()

# Step 6: Main entry point
def main() -> None:
    # we will pass in our TOKEN, it's requierd for the bot to work
    client.run(token=TOKEN)
    
# run the code
if __name__ == '__main__':
    main()