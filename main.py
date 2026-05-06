import discord
import os
from discord.ext import commands

# Configuration des Intents (obligatoire)
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"SatoruBot est en ligne : {bot.user}")

@bot.command()
async def hello(ctx):
    await ctx.send("Salut ! Je suis SatoruBot, prêt à t'aider.")

# On récupère le token depuis les réglages de l'hébergeur
token = os.getenv('DISCORD_TOKEN')
if token:
    bot.run(token)
else:
    print("Erreur : Aucun DISCORD_TOKEN trouvé dans les variables d'environnement.")
