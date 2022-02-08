import os

import discord
from discord.ext import commands

client = commands.Bot(command_prefix="//")


# waiting until bot is "ready" according to discord
@client.event
async def on_ready():
    print("we have logged in successfully")
    await client.change_presence(status=discord.Status.online, activity=discord.Game("Excepting commands"))

for filename in os.listdir('./cogs'):
    if filename.endswith('.py') and filename != "utils.py":
        client.load_extension(f'cogs.{filename[:-3]}')

if __name__ == "__main__":
    client.run(os.environ.get("Discord_Token"))
