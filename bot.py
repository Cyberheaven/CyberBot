import discord
from discord.ext import commands
from dotenv import dotenv_values
import functions.encryption as crypt
import re
import json
import db
from random import randint
from discord import app_commands
from discord.components import *
from test1 import comptiaquiz
from discord.components import *


config = dotenv_values(".env")
intents = discord.Intents.default()
client = discord.Client(intents=intents)
bot = commands.Bot(command_prefix="!",intents=discord.Intents.all())




@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    print(bot.guilds)
    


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
@bot.hybrid_command(name="ceaser", description="encrypt or decrypt a ceaser cipher")
async def ceaser(ctx):
    msg = str(ctx.message.content.strip("!ceaser"))
    num = ""
    text = ""
    for i in str(msg):
        if(i.isdigit()):
            num += i
        else:
            text += i
            
    await ctx.send(crypt.ceasar(text ,int(num)))


@bot.hybrid_command(name="test")
async def test(ctx):
    print(ctx.author)
    print(ctx.author.id)
    print(ctx.author.roles)
    


@bot.hybrid_command(name="leaderboard")
async def leaderboard(ctx):
    a = db.findall()
    string = []
    for i in a:
        string.append(f"Name: {i.username} Points: {i.points}\n")
    await ctx.send("".join(string))

@bot.hybrid_command(name="update")
async def update(ctx):
    print(ctx.author.name)
    if "Ch0ic3" in str(ctx.author.name):
        await bot.tree.sync()
        await ctx.send("Updated command tree")
        return
    else:
        await ctx.send("Something went wrong")

class DefaultButton(discord.ui.Button):
    def __init__(self, custom_id,answer,choices, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.custom_id = custom_id
        self.answer = answer
        self.choices = choices

    async def callback(self, interaction):
        print(self.label)
        user =  db.Leaderboard(
                        userid = interaction.user.id,
                        guilds = interaction.guild.name,
                        plays = 1,
                        wins = 0,
                        points = 0,
                        username = interaction.user.name,
                        losses=0
            )
        try:
            if db.exits(interaction.user.id) == False:
                db.add(user)
        except:
            db.add(user)
        won = False
        view = DefaultView()
        for i in self.choices:
            if self.label == self.answer[0]:
                won = True
                db.play(interaction.user.id,True)
            view.add_item(DefaultButton(label=i[0], disabled=True, custom_id=i, answer=self.answer,choices=self.choices))
        if won == False:
            db.play(interaction.user.id,False)
        await interaction.response.edit_message(view=view)
        


class DefaultView(discord.ui.View):
    def __init__(self):
        super().__init__()


@bot.hybrid_command(name="comptia", description="get a comptia exam question to test your knowledge with")
async def comptia(ctx):
    question, choices, answer = comptiaquiz()
    view = DefaultView()
    for i in choices:
        view.add_item(DefaultButton(label=i[0], custom_id=i, answer=answer,choices=choices))
    string = "\n".join(choices)
    string = question + "\n" + "\n"  + string  
    await ctx.send(string,view=view)



    """
    class view(discord.ui.View,):
        for i in choices:
            print(i)
            @discord.ui.button(label=i)
            async def callback(self,interaction,button):
                button.disabled = True
                if button.label[0] in answer:
                    return await interaction.response.send_message(f"Congrats {button.label} was the right answer!!!",ephemeral=True)
                await interaction.response.edit_message(view=self)
    await ctx.send( view=view())
    return
 """   


@bot.hybrid_command(name="dm")
async def test3(ctx):
    await ctx.author.send("hello")
"""
@bot.hybrid_command(name="test2")
async def test2(ctx):

    async def waitfor(answers):
        msg = await client.wait_for("message",check=check)
        print("TEST")
        if msg != int:
            await ctx.send("ooops your answer wasn't an int. Try again!!!")
            await waitfor()
        else:
            if answers[msg-1]["isCorrect"]:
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
        elif answers[msgnum][msgnum] == False:
            await ctx.send("Worng. Try again.")
    except Exception as E:
        print(E)
        await ctx.send("TRY AGAING")
"""
@bot.hybrid_command(name="delete")
async def delete(ctx):
    if ctx.author == ctx.guild.owner:
        await ctx.channel.purge(limit=int(20))

intents = discord.Intents.default()
intents.message_content = True

bot.run(config["DISCORD-TOKEN"])
