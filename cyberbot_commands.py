import discord
from discord.ext import commands
from database import DatabaseManager
import datetime

class CyberBotCommands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.db = DatabaseManager()
    
    @commands.command(name='track')
    async def track(self, ctx, task_name: str = None, category: str = None):
        """Track a completed task and award 50 points"""
        if not task_name or not category:
            embed = discord.Embed(
                title="❌ Missing Parameters",
                description="Usage: `!track [task_name] [category]`",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
            return
        
        user_id = ctx.author.id
        username = ctx.author.name
        
        # Get or create user
        self.db.get_or_create_user(user_id, username)
        
        # Add task and award points
        if self.db.add_task(user_id, task_name, category):
            embed = discord.Embed(
                title="✅ Task Completed!",
                description=f"**Task:** {task_name}\n**Category:** {category}\n**Points Awarded:** 50",
                color=discord.Color.green()
            )
            embed.set_footer(text=f"Completed by {ctx.author.display_name}")
            await ctx.send(embed=embed)
        else:
            embed = discord.Embed(
                title="❌ Error",
                description="Failed to track task. Please try again.",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
    
    @commands.command(name='stats')
    async def stats(self, ctx):
        """Show user's personal progress and rank"""
        user_id = ctx.author.id
        username = ctx.author.name
        
        # Get or create user
        self.db.get_or_create_user(user_id, username)
        
        # Get user stats
        stats = self.db.get_user_stats(user_id)
        if not stats:
            embed = discord.Embed(
                title="❌ Error",
                description="Could not retrieve your stats.",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
            return
        
        # Get user rank
        rank = self.db.get_user_rank(user_id)
        
        # Get tasks by category
        tasks_by_category = self.db.get_user_tasks_by_category(user_id)
        
        embed = discord.Embed(
            title=f"📊 {stats['username']}'s Learning Progress",
            color=discord.Color.blue()
        )
        
        embed.add_field(name="🏆 Rank", value=f"#{rank}" if rank else "N/A", inline=True)
        embed.add_field(name="💎 Points", value=str(stats['points']), inline=True)
        embed.add_field(name="✅ Completed Tasks", value=str(stats['completed_tasks']), inline=True)
        embed.add_field(name="🎯 Learning Path", value=stats['learning_path'], inline=True)
        
        # Add category breakdown
        if tasks_by_category:
            category_text = "\n".join([f"• {cat}: {count}" for cat, count in tasks_by_category.items()])
            embed.add_field(name="📚 Tasks by Category", value=category_text, inline=False)
        
        embed.set_footer(text=f"Last active: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}")
        embed.set_thumbnail(url=ctx.author.avatar.url if ctx.author.avatar else None)
        
        await ctx.send(embed=embed)
    
    @commands.command(name='leaderboard')
    async def leaderboard(self, ctx):
        """Display the top 10 learners in the server"""
        leaderboard_data = self.db.get_leaderboard(10)
        
        if not leaderboard_data:
            embed = discord.Embed(
                title="🏆 Leaderboard",
                description="No learners found yet. Start tracking your tasks!",
                color=discord.Color.gold()
            )
            await ctx.send(embed=embed)
            return
        
        embed = discord.Embed(
            title="🏆 CyberBot Leaderboard - Top 10",
            description="Top learners in the server",
            color=discord.Color.gold()
        )
        
        for i, user in enumerate(leaderboard_data, 1):
            medal = ""
            if i == 1:
                medal = "🥇"
            elif i == 2:
                medal = "🥈"
            elif i == 3:
                medal = "🥉"
            else:
                medal = f"#{i}"
            
            embed.add_field(
                name=f"{medal} {user['username']}",
                value=f"💎 {user['points']} points | ✅ {user['completed_tasks']} tasks | 🎯 {user['learning_path']}",
                inline=False
            )
        
        embed.set_footer(text="Updated in real-time • Track your progress with !track")
        await ctx.send(embed=embed)
    
    @commands.command(name='setpath')
    async def setpath(self, ctx, path: str = None):
        """Set your learning path focus"""
        if not path:
            embed = discord.Embed(
                title="❌ Missing Parameter",
                description="Usage: `!setpath [path]`\n\nAvailable paths:\n• Cybersecurity\n• Linux Dev\n• Networking\n• Cloud Computing\n• Web Development\n• General",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
            return
        
        user_id = ctx.author.id
        username = ctx.author.name
        
        # Get or create user
        self.db.get_or_create_user(user_id, username)
        
        # Set learning path
        if self.db.set_learning_path(user_id, path):
            embed = discord.Embed(
                title="✅ Learning Path Updated",
                description=f"Your learning path has been set to: **{path}**",
                color=discord.Color.green()
            )
            embed.add_field(name="🎯 Current Focus", value=path, inline=True)
            embed.set_footer(text=f"Updated by {ctx.author.display_name}")
            await ctx.send(embed=embed)
        else:
            embed = discord.Embed(
                title="❌ Error",
                description="Failed to update learning path. Please try again.",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
    
    def cog_unload(self):
        """Clean up when cog is unloaded"""
        self.db.close()

async def setup(bot):
    await bot.add_cog(CyberBotCommands(bot))
