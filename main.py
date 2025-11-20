import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='/', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

# -- FECHA DE UNION --
@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    # Joined at puede ser None en casos muy extraños, así que simplemente maneja eso también
    if member.joined_at is None:
        await ctx.send(f'{member} has no join date.')
    else:
        await ctx.send(f'{member} joined {discord.utils.format_dt(member.joined_at)}')

# -- YOUTUBE --
@bot.command()
async def youtube(ctx):
    await ctx.send(f'https://www.youtube.com')

# -- NUEVO MIEMBRO --
@bot.command
async def on_member_join(self, member):
        guild = member.guild
        if guild.system_channel is not None:
            to_send = f'Welcome {member.mention} to {guild.name}!'
            await guild.system_channel.send(to_send)

bot.run("TOKEN SECRETO")
