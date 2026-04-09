import discord

def basic_embed(title, description):
    return discord.Embed(
        title=title,
        description=description,
        color=discord.Color.blue()
    )