import discord
from discord.ext import commands
import requests
import config_local as config
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO

def crear_carta(imagen_url):

    base = Image.open("card_base.png").convert("RGBA")

    response = requests.get(imagen_url)
    idol_img = Image.open(BytesIO(response.content)).resize((600,800))

    base.paste(idol_img, (100,100))

    buffer = BytesIO()
    base.save(buffer, format="PNG")
    buffer.seek(0)

    return buffer

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix= '$', intents=intents)


@bot.tree.command(name="drop", description="Envía una carta")
async def drop(interaction: discord.Interaction):
    imagen = "https://i.pinimg.com/736x/9f/b6/3d/9fb63dc3a41884114c4ff9f41721df17.jpg"
    carta = crear_carta(imagen)
    await interaction.response.send_message(file=discord.File(carta, "carta.png"))

@drop.error
async def error_type(ctx, error):
    if isinstance(error, commands.errors.MissingRequiredArgument):
        await ctx.send("Tienes que pasarme un Pokemon")

@bot.command()
async def test(ctx, *args):
    respuesta = ' '.join(args)
    await ctx.send(respuesta)

@bot.command()
async def poke(ctx, arg):
    try:
        pokemon = arg.split(" ",1)[0].lower()
        result= requests.get(f"https://pokeapi.co/api/v2/pokemon/{pokemon}")
        if result.text == "Not Found": 
            await ctx.send("Pokemon no encontrado")
        else:
            image_url = result.json()['sprites'] ['front_default']

            print(image_url)
            await ctx.send(image_url)


    except Exception as e:
        print("Error: ", e)

@poke.error
async def error_type(ctx, error):
    if isinstance(error, commands.errors.MissingRequiredArgument):
        await ctx.send("Tienes que pasarme un Pokemon")

GUILD_ID = 1441837622040199350  
guild = discord.Object(id=GUILD_ID)

@bot.event
async def on_ready():
    await bot.tree.sync(guild=guild)  # sincroniza solo en tu servidor
    print(f"Bot listo! {bot.user}")
    print("Comandos registrados:")
    for cmd in bot.tree.walk_commands():
        print(cmd.name)
        
        