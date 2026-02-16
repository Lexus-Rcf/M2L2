import discord
from discord.ext import commands
import os
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

organik = ["daun", "sayur", "kulit pisang ambon"]
anorganik = ["plastik", "besi", "kabel"]

#pake while true
@bot.command()
async def pilih (ctx):
    while True:
        await ctx.send('Masukkan sampah:')

        msg = await bot.wait_for("message")
        if msg.content in organik:
            await ctx.send("masukkan dalam organik")
        elif msg.content in anorganik:
            await ctx.send("Masukkan dalam anorganik")
        else: # kondisi ketika entri yang di input tidak ada maka program berhenti
            await ctx.send("Maaf entri tidak ada, maka program  berhenti")
            break

bot.run("")