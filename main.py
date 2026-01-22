import discord
from discord.ext import commands

# إعدادات الصلاحيات
intents = discord.Intents.default()
intents.message_content = True 

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'🤖 زيكو صاحي وجاهز باسم: {bot.user.name}')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    
    msg = message.content.lower()
    if msg == "شحن":
        await message.reply("ادخل اشحن من موقعنا الرسمي: https://ziko-games-shop.blogspot.com")
    elif msg == "ازيك":
        await message.reply("يا هلا يا بطل! زيكو معاك، أؤمرني؟")

bot.run('MTQ2MzY1MTU5NjAwNDA5ODIwNQ.GluOTv.uSUpWJjnAs4-BrBAM92XW-9Tz-w15cZI_yYw3A')
