from discord import Forbidden
from discord.ext.commands import Cog
from discord.ext.commands import command

from ..db import db

class Welcome(Cog):
	def __init__(self, bot):
		self.bot = bot

	@Cog.listener()
	async def on_ready(self):
		if not self.bot.ready:
			self.bot.cogs_ready.ready_up("welcome")
			
	@command(name="setwelcome", aliases=["setleave"])
    async def say_hello(self, ctx, member, role):
        discord.Color.red()
	if member.role = 935019124063625216:
		welcomechannel = ctx.channel.id 
		await.ctx.channel(" set channel")
		
        
	@Cog.listener()
	async def on_member_join(self, member):
		print("leave")
		await self.bot.get_channel(welcomechannel).send(f"Welcome to **{member.guild.name}** {member.mention}! now leave")
		try:
			await member.send(f"Welcome to **{member.guild.name}**! now leave")

		except Forbidden:
			pass

		await member.add_roles(*(member.guild.get_role(id_) for id_ in (935019124063625216, 935022505276633109)))

	@Cog.listener()
	async def on_member_remove(self, member):
		print("join")
		await self.bot.get_channel(welcomechannel).send(f"{member.display_name} has left {member.guild.name}.")


def setup(bot):
	bot.add_cog(Welcome(bot))
