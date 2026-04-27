import discord
from discord.ext import commands
from dotenv import dotenv_values
import test as qs
import cyberbot_commands
import cyberbot



config = dotenv_values(".env")
client = commands.Bot(command_prefix="!",intents=discord.Intents.all())


@client.event
async def on_ready():
    print(f"Logged in as {client.user}")
    print(client.guilds)
    await client.add_cog(cyberbot_commands.CyberBotCommands(client))
    print("CyberBot commands loaded successfully!")
    await client.add_cog(cyberbot.CyberBotSystem(client))
    print("CyberBot system loaded successfully!")
"""
@client.event
async def on_message(message):
    if "Blume" in str(message.author):
        return
    print(f"Message: {message.content}\nAuthor: {message.author}")
    user = message.author
    roles = user.roles
    print(roles)
    await message.channel.send("bot works")
"""
@client.command(name="test")
async def test(ctx):
    def check(reaction, user):
        return user == ctx.author and str(reaction.emoji) in ["✅"] and reaction.message == msg

    msg = await ctx.send("test")
    await msg.add_reaction("✅")
    confirmation  = await client.wait_for("reaction_add", check=check)
    if confirmation:
        await ctx.send("Worked")
  

@client.command(name="test2")
async def test2(ctx):

    async def waitfor(answers):
        msg = await client.wait_for("message",check=check)
        print("TEST")
        if msg != int:
            await ctx.send("ooops your answer wasn't an int. Try again!!!")
            await waitfor()
        else:
            if answers[msg-1]["isCprrect"]:
                print("True")
      

    def check(m):
        return m.guild == ctx.guild and m.channel == ctx.channel

    q = qs.Question("How does one kill a mockingbird?", "with a rock:True, with a knife, being a idiot, ask chatgpt")
    embed = discord.Embed(title=q.question, description="Remember to only anwser with a number!")
    answers = qs.handleAnws(q)

    for idx, name in enumerate(answers):
        print(name["answer"])
        embed.add_field(name=str(name["answer"]), value=idx)
    await ctx.send(embed=embed)
    msg = await client.wait_for("message", check=check)
    try:
        msgnum = int(msg.content)
        if answers[msgnum]["isCorrect"] == True:
            await ctx.send("Correct Answer !!!")
    except Exception as E:
        print(E)
        await ctx.send("TRY AGAING")

@client.command(name="delete")
async def delete(ctx, number):
    if ctx.author == ctx.guild.owner:
        await ctx.channel.purge(limit=int(number))

intents = discord.Intents.default()
intents.message_content = True

client.run(config["DISCORD-TOKEN"])
