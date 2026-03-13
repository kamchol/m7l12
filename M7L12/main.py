from model import get_class
import os, random
import requests
import discord
import random
from discord.ext import commands
from PIL import Image, ImageOps

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Zalogowaliśmy się jako {bot.user}')

@bot.event
async def on_message_edit(before,after):
    if before.author == bot.user:
        return
    await before.channel.send("Treść wiadomości przed edycją:" + before.content)
    
    
@bot.command()
async def hello(ctx):
    """Says hello too users"""
    await ctx.send(f'Cześć, jestem bot{bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    """Says 5 times he"""
    await ctx.send("he" * count_heh)

@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    await ctx.send(f'{member.name} joined {discord.utils.format_dt(member.joined_at)}')

@bot.command()
async def roll(ctx, dice: str):
    """Rolls a dice in NdN format."""
    try:
        rolls, limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send('Format has to be in NdN!')
        return

    result = ', '.join(str(random.randint(1, limit)) for r in range(rolls))
    await ctx.send(result)
    
@bot.command()
async def repeat(ctx, times: int, content='repeating...'):
    """Repeats a message multiple times."""
    for i in range(times):
        await ctx.send(content)

@bot.command()
async def helpp(ctx):
    await ctx.send(bot.command)
    
@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            await attachment.save(f"./{file_name}")
            image = Image.open(attachment.filename)
            await ctx.send(get_class(model="./keras_model.h5", lables="labels.txt", image= image))
    else:
        await ctx.send("Zapomniałeś przesłać zdjęcie")























































bot.run("")