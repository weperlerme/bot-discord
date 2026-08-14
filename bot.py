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


def get_tips(how_many):
    tips_for_adults = [
        "Cobalah untuk menghindari penggunaan barang sekali pakai, seperti gelas dan botol plastik.",
        "Beralihlah ke e-reader untuk mengurangi konsumsi kertas.",
        "Pilih produk bahan makanan dan makanan ringan dengan kemasan sesedikit mungkin, beli makanan berdasarkan beratnya (tanpa kemasan), dan cobalah beralih ke tas yang dapat digunakan kembali",
        "Cobalah untuk mendaur ulang. Sediakan tempat sampah khusus untuk produk yang dapat didaur ulang dan pindahkan ke tempat daur ulang setelah penuh"
    ]

    tips = random.choices(tips_for_adults, k = how_many)
    return tips

@bot.command('tips')
async def tips(ctx, how_many:int):
    tips_pool = get_tips(how_many)
    tips_msg = "\n".join(tips_pool)
    await ctx.send(tips_msg)

def get_waste_type(waste):
    #standarisasi inputan
    waste = waste.lower().strip()
    non_recyclable_waste = ["food scraps", "dirty tissue", "diaper", "cigarette butt", "styrofoam"]
    recyclable_waste = ["plastic bottle", "plastic cup", "glass bottle", "newspaper", "cardboard", "can"]

    if waste in recyclable_waste:
        return "recycleable waste"
    elif waste in non_recyclable_waste:
        return "non-recycleable waste" 
    else:
        return "no waste"

@bot.command('type')
async def waste_type(ctx, *, waste:str):
    type_waste = get_waste_type(waste)

    await ctx.send(type_waste)

bot.run("")

