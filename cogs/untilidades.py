from discord.ext import commands
import discord

class Utilidades(commands.Cog):
    def init(self, bot):
        self.bot = bot

    @commands.command()
    async def ping(self, ctx):
        await ctx.send(f"Pong! {round(self.bot.latency * 1000)}ms")

    @commands.command()
    async def info_usuario(self, ctx, member: discord.Member = None):
        member = member or ctx.author

        embed = discord.Embed(
            title="Información de usuario",
            description=f"Usuario: {member.name}",
            color=discord.Color.blue()
        )
        embed.add_field(name="ID", value=member.id)
        embed.add_field(name="Cuenta creada", value=member.created_at)

        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Utilidades(bot))