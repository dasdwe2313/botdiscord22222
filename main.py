import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
import traceback

load_dotenv()

# Configurações
BOT_OWNER = "Kennedy"
BOT_VERSION = "1.0"

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

class MyBot(commands.Bot):
    def __init__(self):
        super().__init__(
            command_prefix=commands.when_mentioned_or("!"),
            intents=intents
        )

    async def setup_hook(self):
        for filename in os.listdir("./cogs"):
            if filename.endswith(".py"):
                try:
                    await self.load_extension(f"cogs.{filename[:-3]}")
                    print(f"[✅] Cog carregado: {filename}")
                except Exception:
                    print(f"[❌] Erro ao carregar {filename}")
                    traceback.print_exc()

        await self.tree.sync()
        print("[⚡] Comandos de barra sincronizados!")

bot = MyBot()

@bot.event
async def on_ready():
    print(f"🤖 Logado como {bot.user} (ID: {bot.user.id})")
    await bot.change_presence(
        activity=discord.Game(name=f"Versão {BOT_VERSION} | Dono: {BOT_OWNER}")
    )

TOKEN = os.getenv("TOKEN")
bot.run(TOKEN)
