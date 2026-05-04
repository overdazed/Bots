import discord

COMMAND_PREFIX = "!"

class MyClient(discord.Client):
    async def on_ready(self):
        print('Logged on as {0}!'.format(self.user))
        
    async def on_message(self, message):
        print('Message from {0.author}: {0.content}'.format(message))
        
        # only write an answer, if the user is not a bot
        if message.author.bot:
            # do nothing
            return
        # if message starts with "!", then...
        if message.content[0] == COMMAND_PREFIX:
            # otherwise send this message to user
            await message.channel.send("Hello from Bot")
       
#client = discord.Client(intents=discord.Intents.default())
client = MyClient(intents=discord.Intents.default())
client.run('DISCORD_TOKEN')















# https://www.youtube.com/watch?v=xxWo2GXS0AY&list=PLESMQx4LeD3NmTZ8D1qwQwwSp67kznl-K&index=4