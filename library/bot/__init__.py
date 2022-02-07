from asyncio import sleep
from datetime import datetime
from glob import glob

from discord import Intents
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from discord import Embed, File, DMChannel
from discord.errors import HTTPException, Forbidden
from discord.ext.commands import Cog
from discord.ext.commands import Bot as BotBase
from discord.ext.commands import Context
from discord.ext.commands import (CommandNotFound, BadArgument, MissingRequiredArgument, CommandOnCooldown)
from discord.ext.commands import when_mentioned_or, command, has_permissions

from ..db import db

PREFIX = "//"
channel = 934453030739394652
OWNER_IDS = [543981678029176834]
COGS = [path.split("\\")[-1][:-3] for path in glob("./library/cogs/*.py")]
Tkn = "OTM0NDUyMjcxMjMwNjQ4MzMw.YewSfg.nCLhYkjxYfr4dv - jmEPfngrtwGo"


def get_prefix(bot, message):
    return when_mentioned_or(PREFIX)(bot, message)


class Ready(object):
    def __init__(self):
        for cog in COGS:
            setattr(self, cog, False)

    def ready_up(self, cog):
        setattr(self, cog, True)
        print(f" {cog} cog ready")

    def all_ready(self):
        return all([getattr(self, cog) for cog in COGS])


async def on_disconnect(message):
    print('disconnected')


async def on_connect():
    print('connected')


class Bot(BotBase):
    def __init__(self):
        self.PREFIX = PREFIX
        self.ready = False
        self.cogs_ready = Ready()
        self.guild = None
        self.scheduler = AsyncIOScheduler()

        db.autosave(self.scheduler)
        super().__init__(
            command_prefix=get_prefix,
            owner_ids=OWNER_IDS,
            intents=Intents.all(),
        )

    def setup(self):
        for cog in COGS:
            self.load_extension(f"library.cogs.{cog}")
            print(f" {cog} cog loaded")

        print("setup complete")

    def run(self, version):
        self.VERSION = version
        self.TOKEN = Tkn
        print("running bot...")
        self.setup()
        super().run(self.TOKEN, reconnect=True)

    # async def print_message(self):
    # channel = self.get_channel(934453030739394652)
    # await channel.send("best bot")

    async def on_error(self, err, *args, **kwargs):
        if err == "on_command_error":
            await args[0].send("I dont wanna work")
        raise

    async def on_command_error(self, context, exc):
        if isinstance(exc, CommandNotFound):
            pass
        elif hasattr(exc, "original"):
            raise exc.original
        else:
            raise exc

    async def on_ready(self):
        if not self.ready:
            self.ready = True
            self.stdout = self.get_channel(934453030739394652)
            # self.scheduler.add_job(self.print_message, CronTrigger(second="0,30"))
            self.scheduler.start()
            print("bot ready")

            print("eee")
            while not self.cogs_ready.all_ready():
                await sleep(0.5)

            self.ready = True
            print(" bot ready")

        else:
            print("bot reconnected")

    async def on_message(self, message):
        if not message.author.bot:
            await self.process_commands(message)


bot = Bot()
