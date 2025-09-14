import discord
from discord.ext import commands

BOT_OWNER = "Kennedy"
BOT_VERSION = "1.0"

class HelpMenu(discord.ui.View):
    def __init__(self, bot: commands.Bot):
        super().__init__(timeout=None)
        self.bot = bot

    @discord.ui.select(
        placeholder="Escolha uma categoria...",
        options=[
            discord.SelectOption(label="Música", emoji="🎵"),
            discord.SelectOption(label="Administração", emoji="🛠️"),
            discord.SelectOption(label="Utilidades", emoji="⚙️"),
        ]
    )
    async def menu_callback(self, interaction: discord.Interaction, select: discord.ui.Select):
        category = select.values[0]
        embed = discord.Embed(title=f"📖 Ajuda - {category}", color=0x2ecc71)
        embed.set_footer(text=f"Dono: {BOT_OWNER} | Versão {BOT_VERSION}")

        if category == "Música":
            embed.add_field(name="/play", value="Tocar uma música", inline=False)
            embed.add_field(name="/queue", value="Ver fila de músicas", inline=False)
            embed.add_field(name="/skip", value="Pular música", inline=False)

        elif category == "Administração":
            embed.add_field(name="/ban", value="Banir usuário", inline=False)
            embed.add_field(name="/kick", value="Expulsar usuário", inline=False)
            embed.add_field(name="/clear", value="Apagar mensagens", inline=False)

        elif category == "Utilidades":
            embed.add_field(name="/ping", value="Mostrar latência do bot", inline=False)
            embed.add_field(name="/userinfo", value="Info de um usuário", inline=False)
            embed.add_field(name="/serverinfo", value="Info do servidor", inline=False)

        await interaction.response.edit_message(embed=embed, view=self)

class HelpCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.hybrid_command(description="Mostra o menu de ajuda")
    async def help(self, ctx: commands.Context):
        embed = discord.Embed(
            title="📖 Menu de Ajuda",
            description="Selecione uma categoria abaixo:",
            color=0x3498db
        )
        embed.set_footer(text=f"Dono: {BOT_OWNER} | Versão {BOT_VERSION}")
        await ctx.send(embed=embed, view=HelpMenu(self.bot))

async def setup(bot):
    await bot.add_cog(HelpCog(bot))
