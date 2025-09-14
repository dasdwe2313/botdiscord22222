import discord
from discord.ext import commands
from discord import app_commands

class UtilsCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.hybrid_command(description="Ver a latência do bot")
    async def ping(self, ctx):
        latency = round(self.bot.latency * 1000)
        await ctx.send(embed=discord.Embed(
            description=f"🏓 Pong! Latência: `{latency}ms`",
            color=discord.Color.blurple()
        ))

    @commands.hybrid_command(description="Ver informações de um usuário")
    @app_commands.describe(member="Usuário para mostrar informações")
    async def userinfo(self, ctx, member: discord.Member = None):
        member = member or ctx.author
        embed = discord.Embed(title=f"ℹ️ Informações de {member}", color=member.color)
        embed.set_thumbnail(url=member.avatar.url if member.avatar else member.default_avatar.url)
        embed.add_field(name="🆔 ID", value=member.id, inline=False)
        embed.add_field(name="📅 Entrou no servidor em", value=member.joined_at.strftime("%d/%m/%Y %H:%M:%S"), inline=False)
        embed.add_field(name="👤 Conta criada em", value=member.created_at.strftime("%d/%m/%Y %H:%M:%S"), inline=False)
        roles = ", ".join([role.mention for role in member.roles if role != ctx.guild.default_role])
        embed.add_field(name="🔖 Cargos", value=roles if roles else "Nenhum", inline=False)
        await ctx.send(embed=embed)

    @commands.hybrid_command(description="Ver informações do servidor")
    async def serverinfo(self, ctx):
        guild = ctx.guild
        embed = discord.Embed(title=f"🏠 {guild.name}", color=discord.Color.teal())
        embed.set_thumbnail(url=guild.icon.url if guild.icon else None)
        embed.add_field(name="🆔 ID", value=guild.id, inline=False)
        embed.add_field(name="👑 Dono", value=guild.owner.mention, inline=False)
        embed.add_field(name="👥 Membros", value=guild.member_count, inline=False)
        embed.add_field(name="📅 Criado em", value=guild.created_at.strftime("%d/%m/%Y %H:%M:%S"), inline=False)
        embed.add_field(name="💬 Canais de texto", value=len(guild.text_channels), inline=True)
        embed.add_field(name="🔊 Canais de voz", value=len(guild.voice_channels), inline=True)
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(UtilsCog(bot))
