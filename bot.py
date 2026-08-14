# import discord
# from bot_logic import gen_pass
# from bot_logic import flip_coin
# # Variabel intents menyimpan hak istimewa bot
# intents = discord.Intents.default()
# # Mengaktifkan hak istimewa message-reading
# intents.message_content = True
# # Membuat bot di variabel klien dan mentransfernya hak istimewa
# client = discord.Client(intents=intents)

# @client.event
# async def on_ready():
#     print(f'Kita telah masuk sebagai {client.user}')

# @client.event
# async def on_message(message):
#     if message.author == client.user:
#         return
#     if message.content.startswith('$halo'):
#         await message.channel.send("Hi!")
#     elif message.content.startswith('$bye'):
#         await message.channel.send("\U0001f642")
#     elif message.content.startswith('$pass'):
#         await message.channel.send(gen_pass(10))   
#     elif message.channel.startswith("$coin"):
#         await message.channel.send(   )
#     else:
#         await message.channel.send(message.content)

# client.run("")
import random
import discord
from discord.ext import commands
from bot_logic import gen_pass
from bot_logic import flip_coin

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send('Hi!')

@bot.command()
async def bye(ctx):
    await ctx.send('\U0001f642')

@bot.command()
async def coin(ctx):
    await ctx.send(flip_coin())

@bot.command()
async def genpass(ctx, passlength: int):
    await ctx.send(gen_pass(passlength))

@bot.command()
async def heh(ctx, count_heh=5):
    await ctx.send('he' * count_heh)

@bot.command()
async def ping(ctx):
    await ctx.send('pong')

@bot.command()
async def choose(ctx, *choices: str):
    await ctx.send(random.choice(choices))

@bot.command()
async def repeat(ctx, times: int, *, content='repeating...'):
    for i in range(times):
        await ctx.send(content)

@bot.command()
async def joined(ctx, member: discord.Member):
    if member.joined_at is None:
        await ctx.send(f'{member} has no join date.')
    else:
        await ctx.send(f'{member} joined {discord.utils.format_dt(member.joined_at)}')\
        
@bot.command()
async def animals(ctx):
    animals = [
        "https://i.imgur.com/8QfQ4Z1.jpeg",
        "https://i.imgur.com/2Zt5V9Y.jpeg",
        "https://i.imgur.com/7M6L3Kx.jpeg"
    ]
    await ctx.send(random.choice(animals))
    
bot.run("")
