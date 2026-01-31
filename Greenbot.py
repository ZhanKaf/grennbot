import discord
from discord.ext import commands
import os,random
import requests
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'You have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send("hello juga,aku adalah robot pencinta lingkungan🌱")

@bot.command()
async def tips(ctx):
    kumpulan_tips = [
        "membuang sampah pada tempatnya",
          "mengurangi plastik sekali pakai",
            "menghemat air dan listrik, serta menanam pohon."
    ]
    tips = random.choice(kumpulan_tips)
    await ctx.send(tips)

@bot.command()
async def terurai(ctx, *, benda: str):
    data = {
        "plastik": "Botol plastik membutuhkan sekitar 450 tahun untuk terurai.",
        "kertas": "Kertas membutuhkan sekitar 2-6 minggu untuk terurai."
    }
    if benda in data:
        await ctx.send(f"{data[benda]}")
    else:
        await ctx.send(f"maaf, data benda tersebut belum tersedia  ")
bot.run()
