import discord
from discord.ext import commands
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='/', intents=intents)
@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')
@bot.command()    
async def bir(ctx):
    await ctx.send(f"İşte Dünyayı En Fazla Kirleten Atıklar: Plastık,e-cop vb" )
bot.run("your discord bot token")