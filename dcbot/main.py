import discord
from discord.ext import commands, tasks
import datetime
import pytz
import os

# --- AYARLAR ---
TOKEN = os.getenv("TOKEN") # Discord bot tokenini buraya veya Render ayarlarına koy
Kanal_ID = 1234567890 # Alarm mesajının gideceği kanal ID'sini yaz
TR_SAAT = pytz.timezone('Europe/Istanbul')

bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())

@bot.event
async def on_ready():
    print(f"{bot.user} 7/24 Nöbetçi Modunda Aktif!")
    pazar_kontrol.start()

@tasks.loop(minutes=1)
async def pazar_kontrol():
    simdi = datetime.datetime.now(TR_SAAT)
    # Her saatin 55. dakikasında (Örn: 08:55, 09:55)
    if simdi.minute == 55:
        kanal = bot.get_channel(Kanal_ID)
        if kanal:
            embed = discord.Embed(title="🚨 PAZAR SIFIRLANMASINA SON 5 DAKİKA!", 
                                  description="Hazırlanın! @everyone", color=0xff0000)
            await kanal.send(embed=embed)
    
    # Her saat başında (Örn: 09:00, 10:00)
    if simdi.minute == 0:
        kanal = bot.get_channel(Kanal_ID)
        if kanal:
            embed = discord.Embed(title="🔥 PAZAR SIFIRLANIYOR!", 
                                  description="Mermi fiyatları düşmek üzere! @everyone", color=0xffa500)
            await kanal.send(embed=embed)

@bot.command()
async def reset(ctx):
    simdi = datetime.datetime.now(TR_SAAT)
    kalan_dakika = 60 - simdi.minute
    embed = discord.Embed(title="⏳ Pazar Durumu", 
                          description=f"Bir sonraki sıfırlanmaya **{kalan_dakika} dakika** kaldı.", color=0x00ff00)
    await ctx.send(embed=embed)

# Render'da botun kapanmaması için küçük bir server
from flask import Flask
from threading import Thread
app = Flask('')
@app.route('/')
def home(): return "Bot Calisiyor!"
def run(): app.run(host='0.0.0.0', port=8080)
Thread(target=run).start()

bot.run(TOKEN)