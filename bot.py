import discord
from discord.ext import commands
from AI import FusionBrainAPI
from config import TOKEN, API_KEY, SECRET_KEY
import os

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)



@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    prompt = message.content
    api = FusionBrainAPI('https://api-key.fusionbrain.ai/', API_KEY, SECRET_KEY)
    
    model_id = api.get_pipeline()
    uuid = api.generate(prompt, model_id)
    images = api.check_generation(uuid)[0]

    file_path = "generated_iamge.png"
    api.save_image(images, file_path)

    with open(file_path, "rb") as photo:
        await message.channel.send(file=discord.File(photo, "generated_image.png"))


    os .remove(file_path)



bot.run(TOKEN)
