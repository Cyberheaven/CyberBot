import discord
import os
import asyncio
from dotenv import load_dotenv
import google.generativeai as genai
from discord import app_commands
from discord.ext import commands
import cyberbot_2026

# Load environment variables
load_dotenv()

class CyberBot(discord.Client):
    def __init__(self):
        # Define intents
        intents = discord.Intents.default()
        intents.message_content = True
        intents.guilds = True
        intents.members = True
        
        # Initialize client with intents
        super().__init__(intents=intents)
        
        # Initialize command tree for slash commands
        self.tree = app_commands.CommandTree(self)
        
        # Initialize Gemini AI client
        self.genai_client = None
        self.setup_ai()
        
        # Store CyberBot module
        self.ashborn = None
    
    def setup_ai(self):
        """Initialize the Google Generative AI client"""
        try:
            api_key = os.getenv('GEMINI_API_KEY')
            if not api_key:
                print("Warning: GEMINI_API_KEY not found in environment variables")
                return
            
            # Initialize the new genai client
            self.genai_client = genai.Client(api_key=api_key)
            print("✅ Gemini AI client initialized successfully")
        except Exception as e:
            print(f"❌ Failed to initialize Gemini AI client: {e}")
    
    async def setup_hook(self):
        """Called when the bot is ready to set up the command tree"""
        # Register slash commands
        await self.tree.sync()
        print("✅ Slash commands synced")
        
        # Register CyberBot commands
        self.cyberbot = cyberbot_2026.CyberBotSystem(self)
        await self.cyberbot.setup_commands()
        print("✅ CyberBot system initialized")
    
    async def on_ready(self):
        """Called when the bot is ready"""
        print(f"✅ Logged in as {self.user}")
        print(f"✅ Bot ID: {self.user.id}")
        print(f"✅ Connected to {len(self.guilds)} guilds")
        
        # Set bot status
        await self.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.listening,
                name="/ask | /log | /leaderboard"
            )
        )
    
    async def on_guild_join(self, guild):
        """Called when bot joins a new guild"""
        print(f"✅ Joined new guild: {guild.name}")
        # Sync commands for the new guild
        await self.tree.sync(guild=guild)
    
    async def ask_gemini(self, prompt: str) -> str:
        """Query Gemini AI with the new SDK"""
        if not self.genai_client:
            return "❌ AI service is not available. Please check the API configuration."
        
        try:
            # Use the new genai client structure
            response = self.genai_client.models.generate_content(
                model="gemini-2.0-flash-exp",
                contents=prompt
            )
            return response.text
        except Exception as e:
            print(f"❌ Error querying Gemini: {e}")
            return f"❌ Error: {str(e)}"

# Initialize the bot
bot = CyberBot()

# Slash command: /ask
@bot.tree.command(name="ask", description="Ask the AI assistant anything")
@app_commands.describe(
    question="The question you want to ask the AI"
)
async def ask_slash(interaction: discord.Interaction, question: str):
    """Handle the /ask slash command"""
    await interaction.response.defer()  # Defer response as AI might take time
    
    try:
        # Query Gemini AI
        response = await bot.ask_gemini(question)
        
        # Handle character limits
        if len(response) > 1900:  # Leave room for formatting
            # Split into chunks
            chunks = [response[i:i+1900] for i in range(0, len(response), 1900)]
            
            # Send first chunk as embed
            embed = discord.Embed(
                title="🤖 AI Response",
                description=chunks[0],
                color=discord.Color.blue()
            )
            embed.set_footer(text=f"Asked by {interaction.user.display_name}")
            await interaction.followup.send(embed=embed)
            
            # Send remaining chunks
            for i, chunk in enumerate(chunks[1:], 2):
                embed = discord.Embed(
                    title=f"🤖 AI Response (Part {i})",
                    description=chunk,
                    color=discord.Color.blue()
                )
                await interaction.followup.send(embed=embed)
        else:
            # Send single response
            embed = discord.Embed(
                title="🤖 AI Response",
                description=response,
                color=discord.Color.blue()
            )
            embed.set_footer(text=f"Asked by {interaction.user.display_name}")
            await interaction.followup.send(embed=embed)
            
    except Exception as e:
        error_embed = discord.Embed(
            title="❌ Error",
            description=f"Failed to process your question: {str(e)}",
            color=discord.Color.red()
        )
        await interaction.followup.send(embed=error_embed)

# Error handler for slash commands
@bot.tree.error
async def on_command_error(interaction: discord.Interaction, error: app_commands.AppCommandError):
    """Handle command errors"""
    if isinstance(error, app_commands.CommandOnCooldown):
        await interaction.response.send_message(
            f"⏱️ This command is on cooldown. Try again in {error.retry_after:.2f} seconds.",
            ephemeral=True
        )
    elif isinstance(error, app_commands.MissingPermissions):
        await interaction.response.send_message(
            "❌ You don't have permission to use this command.",
            ephemeral=True
        )
    else:
        await interaction.response.send_message(
            f"❌ An error occurred: {str(error)}",
            ephemeral=True
        )

# Legacy command support (optional)
@bot.event
async def on_message(message):
    """Handle legacy prefix commands"""
    if message.author == bot.user:
        return
    
    # Handle legacy commands if needed
    if message.content.startswith('!'):
        await message.channel.send(
            "🔄 CyberBot has been upgraded to 2026 standards! "
            "Please use slash commands instead (type `/` to see available commands)."
        )

def main():
    """Main function to run the bot"""
    # Check for required environment variables
    required_vars = ['DISCORD_TOKEN', 'GEMINI_API_KEY']
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    
    if missing_vars:
        print("❌ Missing required environment variables:")
        for var in missing_vars:
            print(f"   - {var}")
        print("\nPlease set these variables in your .env file")
        return
    
    # Run the bot
    try:
        bot.run(os.getenv('DISCORD_TOKEN'))
    except Exception as e:
        print(f"❌ Failed to start bot: {e}")

if __name__ == "__main__":
    main()
