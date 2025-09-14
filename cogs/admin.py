import discord
from discord.ext import commands
from discord import app_commands

class AdminCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.hybrid_command(description="Banir um usuário do servidor")
    @app_commands.describe(member="Usuário para banir", reason="Motivo do banimento")
    @commands.has_permissions(ban_members=True)
    async def ban(self, ctx, member: discord.Member, *, reason: str = "Sem motivo"):
        await member.ban(reason=reason)
        await ctx.send(embed=discord.Embed(
            description=f"🚫 {member.mention} foi **banido**.\nMotivo: `{reason}`",
            color=discord.Color.red()
        ))

    @commands.hybrid_command(description="Expulsar um usuário do servidor")
    @app_commands.describe(member="Usuário para expulsar", reason="Motivo da expulsão")
    @commands.has_permissions(kick_members=True)
    async def kick(self, ctx, member: discord.Member, *, reason: str = "Sem motivo"):
        await member.kick(reason=reason)
        await ctx.send(embed=discord.Embed(
            description=f"👢 {member.mention} foi **expulso**.\nMotivo: `{reason}`",
            color=discord.Color.orange()
        ))

    @commands.hybrid_command(description="Apagar mensagens do chat")
    @app_commands.describe(amount="Quantidade de mensagens para apagar (1-100)")
    @commands.has_permissions(manage_messages=True)
    async def clear(self, ctx, amount: int = 5):
        if amount < 1 or amount > 100:
            return await ctx.send("⚠️ Coloque um valor entre 1 e 100.", ephemeral=True)

        await ctx.channel.purge(limit=amount + 1)
        msg = await ctx.send(embed=discord.Embed(
            description=f"🧹 Apaguei `{amount}` mensagens.",
            color=discord.Color.green()
        ))
        await msg.delete(delay=5)

async def setup(bot):
    await bot.add_cog(AdminCog(bot))
