import discord
from discord.ext import commands
import psycopg2
import os
from dotenv import load_dotenv
from datetime import datetime
import math

load_dotenv()

class CyberBotSystem(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.conn = None
        self.cursor = None
        self.connect_database()
        self.create_tables()
    
    def connect_database(self):
        """Connect to PostgreSQL database"""
        try:
            self.conn = psycopg2.connect(
                host=os.getenv('DB_HOST', 'localhost'),
                database=os.getenv('DB_NAME', 'cyberbot'),
                user=os.getenv('DB_USER', 'postgres'),
                password=os.getenv('DB_PASSWORD'),
                port=os.getenv('DB_PORT', '5432')
            )
            self.cursor = self.conn.cursor()
            print("CyberBot: Database connection successful")
        except Exception as e:
            print(f"CyberBot: Database connection failed: {e}")
            raise
    
    def create_tables(self):
        """Create necessary tables for the CyberBot system"""
        try:
            # CyberBot users table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS ashborn_users (
                    user_id BIGINT PRIMARY KEY,
                    username VARCHAR(100) NOT NULL,
                    total_xp INTEGER DEFAULT 0,
                    study_sessions INTEGER DEFAULT 0,
                    total_study_time INTEGER DEFAULT 0,
                    learning_path VARCHAR(50) DEFAULT 'Unspecified',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_study TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Study sessions table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS study_sessions (
                    id SERIAL PRIMARY KEY,
                    user_id BIGINT REFERENCES ashborn_users(user_id),
                    topic VARCHAR(200) NOT NULL,
                    duration INTEGER NOT NULL,
                    xp_gained INTEGER NOT NULL,
                    session_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create indexes
            self.cursor.execute("CREATE INDEX IF NOT EXISTS idx_ashborn_users_xp ON ashborn_users (total_xp DESC)")
            self.cursor.execute("CREATE INDEX IF NOT EXISTS idx_study_sessions_user_id ON study_sessions (user_id)")
            self.cursor.execute("CREATE INDEX IF NOT EXISTS idx_study_sessions_date ON study_sessions (session_date)")
            
            self.conn.commit()
            print("CyberBot: Tables created successfully")
        except Exception as e:
            print(f"CyberBot: Error creating tables: {e}")
            self.conn.rollback()
            raise
    
    def get_shadow_level(self, xp):
        """Calculate Shadow level based on XP"""
        if xp < 100:
            return "Shadow Initiate", 0, 100
        elif xp < 250:
            return "Shadow Apprentice", 100, 250
        elif xp < 500:
            return "Shadow Adept", 250, 500
        elif xp < 1000:
            return "Shadow Expert", 500, 1000
        elif xp < 2000:
            return "Shadow Master", 1000, 2000
        elif xp < 3500:
            return "Shadow Elite", 2000, 3500
        elif xp < 5000:
            return "Shadow Legend", 3500, 5000
        else:
            return "Shadow Immortal", 5000, float('inf')
    
    def calculate_xp(self, duration):
        """Calculate XP based on study duration (1 XP per minute, bonus for longer sessions)"""
        base_xp = duration
        if duration >= 60:  # 1 hour bonus
            base_xp += 20
        elif duration >= 30:  # 30 min bonus
            base_xp += 10
        return base_xp
    
    def get_or_create_user(self, user_id, username):
        """Get existing user or create new one"""
        try:
            self.cursor.execute("SELECT * FROM ashborn_users WHERE user_id = %s", (user_id,))
            user = self.cursor.fetchone()
            
            if not user:
                self.cursor.execute("""
                    INSERT INTO ashborn_users (user_id, username) 
                    VALUES (%s, %s)
                """, (user_id, username))
                self.conn.commit()
                return True
            else:
                # Update username if changed
                self.cursor.execute("""
                    UPDATE ashborn_users 
                    SET username = %s 
                    WHERE user_id = %s
                """, (username, user_id))
                self.conn.commit()
                return False
        except Exception as e:
            print(f"Error in get_or_create_user: {e}")
            self.conn.rollback()
            return False
    
    def log_study_session(self, user_id, topic, duration):
        """Log a study session and award XP"""
        try:
            xp_gained = self.calculate_xp(duration)
            
            # Insert study session
            self.cursor.execute("""
                INSERT INTO study_sessions (user_id, topic, duration, xp_gained)
                VALUES (%s, %s, %s, %s)
            """, (user_id, topic, duration, xp_gained))
            
            # Update user stats
            self.cursor.execute("""
                UPDATE ashborn_users 
                SET total_xp = total_xp + %s,
                    study_sessions = study_sessions + 1,
                    total_study_time = total_study_time + %s,
                    last_study = CURRENT_TIMESTAMP
                WHERE user_id = %s
            """, (xp_gained, duration, user_id))
            
            self.conn.commit()
            return xp_gained
        except Exception as e:
            print(f"Error logging study session: {e}")
            self.conn.rollback()
            return 0
    
    def get_user_stats(self, user_id):
        """Get comprehensive user statistics"""
        try:
            self.cursor.execute("""
                SELECT username, total_xp, study_sessions, total_study_time, learning_path
                FROM ashborn_users 
                WHERE user_id = %s
            """, (user_id,))
            
            result = self.cursor.fetchone()
            if result:
                return {
                    'username': result[0],
                    'total_xp': result[1],
                    'study_sessions': result[2],
                    'total_study_time': result[3],
                    'learning_path': result[4]
                }
            return None
        except Exception as e:
            print(f"Error getting user stats: {e}")
            return None
    
    def get_leaderboard(self, limit=10):
        """Get top users by XP"""
        try:
            self.cursor.execute("""
                SELECT username, total_xp, study_sessions, learning_path
                FROM ashborn_users 
                ORDER BY total_xp DESC
                LIMIT %s
            """, (limit,))
            
            results = self.cursor.fetchall()
            return [
                {
                    'username': row[0],
                    'total_xp': row[1],
                    'study_sessions': row[2],
                    'learning_path': row[3]
                }
                for row in results
            ]
        except Exception as e:
            print(f"Error getting leaderboard: {e}")
            return []
    
    def get_user_rank(self, user_id):
        """Get user's rank on the leaderboard"""
        try:
            self.cursor.execute("""
                SELECT COUNT(*) + 1 
                FROM ashborn_users 
                WHERE total_xp > (SELECT total_xp FROM ashborn_users WHERE user_id = %s)
            """, (user_id,))
            
            rank = self.cursor.fetchone()[0]
            return rank
        except Exception as e:
            print(f"Error getting user rank: {e}")
            return None
    
    def set_learning_path(self, user_id, path):
        """Set user's learning path"""
        try:
            self.cursor.execute("""
                UPDATE ashborn_users 
                SET learning_path = %s
                WHERE user_id = %s
            """, (path, user_id))
            
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Error setting learning path: {e}")
            self.conn.rollback()
            return False
    
    @commands.command(name='log-study')
    async def log_study(self, ctx, topic: str = None, duration: str = None):
        """Log study session and earn XP"""
        if not topic or not duration:
            embed = discord.Embed(
                title="❌ Missing Parameters",
                description="Usage: `!log-study [topic] [duration]`",
                color=discord.Color.red()
            )
            embed.add_field(name="Example", value="`!log-study \"Network Security\" 45`", inline=False)
            embed.add_field(name="Duration Format", value="Enter duration in minutes (e.g., 30, 45, 60)", inline=False)
            await ctx.send(embed=embed)
            return
        
        try:
            duration_int = int(duration)
            if duration_int <= 0 or duration_int > 480:  # Max 8 hours
                embed = discord.Embed(
                    title="❌ Invalid Duration",
                    description="Duration must be between 1 and 480 minutes",
                    color=discord.Color.red()
                )
                await ctx.send(embed=embed)
                return
        except ValueError:
            embed = discord.Embed(
                title="❌ Invalid Duration",
                description="Duration must be a valid number in minutes",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
            return
        
        user_id = ctx.author.id
        username = ctx.author.name
        
        # Get or create user
        self.get_or_create_user(user_id, username)
        
        # Log study session
        xp_gained = self.log_study_session(user_id, topic, duration_int)
        
        if xp_gained > 0:
            # Get updated stats
            stats = self.get_user_stats(user_id)
            shadow_level, min_xp, max_xp = self.get_shadow_level(stats['total_xp'])
            progress = min(100, ((stats['total_xp'] - min_xp) / (max_xp - min_xp)) * 100) if max_xp != float('inf') else 100
            
            embed = discord.Embed(
                title="✅ Study Session Logged!",
                description=f"**Topic:** {topic}\n**Duration:** {duration_int} minutes\n**XP Gained:** {xp_gained}",
                color=discord.Color.green()
            )
            
            embed.add_field(name="📊 Updated Stats", value=f"**Total XP:** {stats['total_xp']}\n**Shadow Level:** {shadow_level}", inline=True)
            embed.add_field(name="📈 Progress", value=f"**Level Progress:** {progress:.1f}%", inline=True)
            
            embed.set_footer(text=f"Logged by {ctx.author.display_name}")
            await ctx.send(embed=embed)
        else:
            embed = discord.Embed(
                title="❌ Error",
                description="Failed to log study session. Please try again.",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
    
    @commands.command(name='profile')
    async def profile(self, ctx):
        """Display your personal profile and stats"""
        user_id = ctx.author.id
        username = ctx.author.name
        
        # Get or create user
        self.get_or_create_user(user_id, username)
        
        # Get user stats
        stats = self.get_user_stats(user_id)
        if not stats:
            embed = discord.Embed(
                title="❌ Error",
                description="Could not retrieve your profile.",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
            return
        
        # Get shadow level and progress
        shadow_level, min_xp, max_xp = self.get_shadow_level(stats['total_xp'])
        progress = min(100, ((stats['total_xp'] - min_xp) / (max_xp - min_xp)) * 100) if max_xp != float('inf') else 100
        xp_to_next = max_xp - stats['total_xp'] if max_xp != float('inf') else 0
        
        # Get user rank
        rank = self.get_user_rank(user_id)
        
        # Calculate average session time
        avg_session = stats['total_study_time'] / stats['study_sessions'] if stats['study_sessions'] > 0 else 0
        
        embed = discord.Embed(
            title=f"👤 {stats['username']}'s Shadow Profile",
            color=discord.Color.purple()
        )
        
        embed.set_thumbnail(url=ctx.author.avatar.url if ctx.author.avatar else None)
        
        embed.add_field(name="🏆 Rank", value=f"#{rank}" if rank else "N/A", inline=True)
        embed.add_field(name="💎 Total XP", value=str(stats['total_xp']), inline=True)
        embed.add_field(name="⚔️ Shadow Level", value=shadow_level, inline=True)
        
        embed.add_field(name="📚 Study Sessions", value=str(stats['study_sessions']), inline=True)
        embed.add_field(name="⏱️ Total Study Time", value=f"{stats['total_study_time']} minutes", inline=True)
        embed.add_field(name="📊 Avg Session", value=f"{avg_session:.1f} minutes", inline=True)
        
        embed.add_field(name="🎯 Learning Path", value=stats['learning_path'], inline=True)
        
        # Progress bar
        progress_bar = "█" * int(progress // 10) + "░" * (10 - int(progress // 10))
        embed.add_field(
            name="📈 Level Progress", 
            value=f"`{progress_bar}` {progress:.1f}%\n*{xp_to_next} XP to next level*" if xp_to_next > 0 else f"`{progress_bar}` MAX LEVEL",
            inline=False
        )
        
        embed.set_footer(text=f"Shadow Initiate • Last studied: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        
        await ctx.send(embed=embed)
    
    @commands.command(name='leaderboard')
    async def leaderboard(self, ctx):
        """Display the top Shadow learners"""
        leaderboard_data = self.get_leaderboard(10)
        
        if not leaderboard_data:
            embed = discord.Embed(
                title="🏆 Shadow Leaderboard",
                description="No learners found yet. Start logging your study sessions!",
                color=discord.Color.gold()
            )
            await ctx.send(embed=embed)
            return
        
        embed = discord.Embed(
            title="🏆 Shadow Leaderboard - Top 10",
            description="The most dedicated Shadow learners",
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
            
            shadow_level, _, _ = self.get_shadow_level(user['total_xp'])
            
            embed.add_field(
                name=f"{medal} {user['username']}",
                value=f"💎 {user['total_xp']} XP | ⚔️ {shadow_level}\n📚 {user['study_sessions']} sessions | 🎯 {user['learning_path']}",
                inline=False
            )
        
        embed.set_footer(text="Updated in real-time • Log your studies with !log-study")
        await ctx.send(embed=embed)
    
    def cog_unload(self):
        """Clean up when cog is unloaded"""
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()

async def setup(bot):
    await bot.add_cog(CyberBotSystem(bot))
