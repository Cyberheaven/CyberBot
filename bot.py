import discord
from discord.ext import commands
from dotenv import dotenv_values
import functions.encryption as crypt
import re
import json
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
    f = open("questions.json")
    data = json.load(f)
    data = dict(data)
    rand = randint(0,len(data["questions"]) - 1)
    quest = data["questions"][rand]
    correct =quest["correct_choice"]
    await ctx.send(quest["question"])
    for x, i in quest["choices"].items():
        class myview(discord.ui.View):
            @discord.ui.button(label=x)
            async def callback(self,interaction,button):
                button.disabled = True
                if button.label == correct:
                    return await interaction.response.send_message(f"Congrats {button.label} was the right answer!!!",ephemeral=True)
                await interaction.response.edit_message(view=self)
        await ctx.send(i,view=myview())


@bot.hybrid_command(name="update")
async def update(ctx):
    await bot.tree.sync()
    ctx.send("Updated command tree")
    return

class DefaultButton(discord.ui.Button):
    def __init__(self, custom_id,answer, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.custom_id = custom_id
        self.answer = answer

    async def callback(self, interaction):
        print(self.label)
        if self.label[0] in self.answer:
            print("correct")
            await interaction.response.send_message(f"Congrats {self.label} was the right answer!", ephemeral=True)


class DefaultView(discord.ui.View):
    def __init__(self):
        super().__init__()


@bot.hybrid_command(name="comptia", description="get a comptia exam question to test your knowledge with")
async def comptia(ctx):
    question, choices, answer = comptiaquiz()
    view = DefaultView()
    for i in choices:
        view.add_item(DefaultButton(label=i[0], custom_id=i, answer=answer))
    
    string = "\n".join(choices)
    string = "Explanation:\n" + question + "\n" + string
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
