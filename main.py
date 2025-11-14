import discord
from discord.ext import commands

intents = discord.Intents.all()
bot = commands.Bot(".", intents=intents)

@bot.event
async def on_ready():
    print("Bot inicializado com sucesso!")

    @bot.command()
    async def ola(ctx):
        await ctx.reply("Olá, tudo bem?")



bot.run("MTQzODkzNzU3ODE5OTA1NjQ3NQ.GlELJz.RjFj3TIt3VttZIv9jQxTF7MacHE-Mp5H9CuK-s")
