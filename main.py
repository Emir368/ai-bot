import discord
from discord.ext import commands
from model import get_class

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
@bot.command()
async def check(ctx):
    if not ctx.message.attachments:
        await ctx.send("görsel göndermeyi unuttun görsel yükle :()")
        return

    for attachment in ctx.message.attachments:
        if not attachment.filename.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
            await ctx.send("yanlış format, resim gönder!")
            continue
        try:
            await attachment.save(f"./{attachment.filename}")
            label, confidence = get_class("keras_model.h5", "labels.txt", f"./{attachment.filename}")
            await ctx.send(f"bu fotoğraf bana {round(confidence * 100)}% ihtimalle {label} gibi görünüyor")
        except Exception:
            await ctx.send("bir arıza oluştu, farklı bir fotoğraf ekle :(")

bot.run("discort token")