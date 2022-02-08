from discord.ext import commands
import discord


def create_basic_embed(title, description, user):
    embed = discord.Embed(title=title, description=description)
    embed.set_author(name=user)
    return embed


class Fun(commands.Cog):

    def __init__(self, client):
        self.client = client

    @commands.command(name="Fun", aliases=["f"])
    async def fun(self, ctx):
        await ctx.send(embed=create_basic_embed("Fun", "Fun\nFun fun fun.", ctx.author.name))


def setup(client):
    client.add_cog(Fun(client))
