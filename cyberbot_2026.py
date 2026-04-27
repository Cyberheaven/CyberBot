import discord
import sqlite3
import os
from datetime import datetime
from discord import app_commands
from discord.ext import commands

class CyberBotSystem:
    def __init__(self, bot):
        self.bot = bot
        self.db_path = "ashborn.db"
        self.init_database()
    
    def init_database(self):
        """Initialize SQLite database for CyberBot system"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Create users table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    user_id INTEGER PRIMARY KEY,
                    username TEXT NOT NULL,
                    xp INTEGER DEFAULT 0,
                    level INTEGER DEFAULT 1,
                    last_task TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_active TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create tasks table for logging
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER,
                    category TEXT NOT NULL,
                    task_details TEXT NOT NULL,
                    xp_earned INTEGER NOT NULL,
                    completed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users (user_id)
                )
            """)
            
            # Create indexes for performance
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_users_xp ON users (xp DESC)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_tasks_user_id ON tasks (user_id)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_tasks_category ON tasks (category)")
            
            conn.commit()
            conn.close()
            print("✅ CyberBot SQLite database initialized")
        except Exception as e:
            print(f"❌ Failed to initialize CyberBot database: {e}")
            raise
    
    def get_user(self, user_id: int, username: str) -> dict:
        """Get or create user in database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            # Check if user exists
            cursor.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
            user = cursor.fetchone()
            
            if not user:
                # Create new user
                cursor.execute("""
                    INSERT INTO users (user_id, username) 
                    VALUES (?, ?)
                """, (user_id, username))
                conn.commit()
                
                # Get the newly created user
                cursor.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
                user = cursor.fetchone()
            else:
                # Update username and last active
                cursor.execute("""
                    UPDATE users 
                    SET username = ?, last_active = CURRENT_TIMESTAMP 
                    WHERE user_id = ?
                """, (username, user_id))
                conn.commit()
            
            # Return user data as dict
            columns = [desc[0] for desc in cursor.description]
            user_dict = dict(zip(columns, user))
            return user_dict
            
        except Exception as e:
            print(f"❌ Error getting user: {e}")
            return None
        finally:
            conn.close()
    
    def calculate_xp(self, category: str, task_details: str) -> int:
        """Calculate XP based on category and task complexity"""
        # Base XP values by category
        category_multipliers = {
            'cyber': 15,      # Cybersecurity tasks
            'it': 10,         # IT support tasks
            'dev': 20,        # Development tasks
            'network': 12,    # Networking tasks
            'linux': 18,      # Linux tasks
            'general': 8      # General tasks
        }
        
        base_xp = category_multipliers.get(category.lower(), 8)
        
        # Bonus XP for longer task descriptions (indicates complexity)
        length_bonus = min(len(task_details) // 50, 10)  # Max 10 bonus XP
        
        return base_xp + length_bonus
    
    def update_user_xp(self, user_id: int, xp_earned: int, task_details: str):
        """Update user XP and level"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            # Update user XP and last task
            cursor.execute("""
                UPDATE users 
                SET xp = xp + ?, 
                    level = (xp + ?) / 100 + 1,
                    last_task = ?,
                    last_active = CURRENT_TIMESTAMP
                WHERE user_id = ?
            """, (xp_earned, xp_earned, task_details[:100], user_id))
            
            conn.commit()
            return True
        except Exception as e:
            print(f"❌ Error updating user XP: {e}")
            return False
        finally:
            conn.close()
    
    def log_task(self, user_id: int, category: str, task_details: str, xp_earned: int):
        """Log a completed task"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
                INSERT INTO tasks (user_id, category, task_details, xp_earned)
                VALUES (?, ?, ?, ?)
            """, (user_id, category, task_details, xp_earned))
            
            conn.commit()
            return True
        except Exception as e:
            print(f"❌ Error logging task: {e}")
            return False
        finally:
            conn.close()
    
    def get_leaderboard(self, limit: int = 10) -> list:
        """Get top users by XP"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
                SELECT username, xp, level, 
                       (SELECT COUNT(*) FROM tasks WHERE user_id = u.user_id) as task_count
                FROM users u
                ORDER BY xp DESC
                LIMIT ?
            """, (limit,))
            
            results = cursor.fetchall()
            return [
                {
                    'username': row[0],
                    'xp': row[1],
                    'level': row[2],
                    'task_count': row[3]
                }
                for row in results
            ]
        except Exception as e:
            print(f"❌ Error getting leaderboard: {e}")
            return []
        finally:
            conn.close()
    
    def get_user_rank(self, user_id: int) -> int:
        """Get user's rank on leaderboard"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
                SELECT COUNT(*) + 1 
                FROM users 
                WHERE xp > (SELECT xp FROM users WHERE user_id = ?)
            """, (user_id,))
            
            rank = cursor.fetchone()[0]
            return rank
        except Exception as e:
            print(f"❌ Error getting user rank: {e}")
            return None
        finally:
            conn.close()
    
    async def setup_commands(self):
        """Setup slash commands for CyberBot system"""
        
        @self.bot.tree.command(name="log", description="Log a completed task and earn XP")
        @app_commands.describe(
            category="Task category (Cyber, IT, Dev, Network, Linux, General)",
            task_details="Description of what you accomplished"
        )
        async def log_slash(interaction: discord.Interaction, category: str, task_details: str):
            """Handle the /log slash command"""
            await interaction.response.defer()
            
            # Validate category
            valid_categories = ['cyber', 'it', 'dev', 'network', 'linux', 'general']
            if category.lower() not in valid_categories:
                await interaction.followup.send(
                    "❌ Invalid category. Valid categories: " + ", ".join(valid_categories),
                    ephemeral=True
                )
                return
            
            # Get or create user
            user = self.get_user(interaction.user.id, interaction.user.name)
            if not user:
                await interaction.followup.send("❌ Failed to create user profile.", ephemeral=True)
                return
            
            # Calculate XP
            xp_earned = self.calculate_xp(category, task_details)
            
            # Log task and update user
            if self.log_task(interaction.user.id, category, task_details, xp_earned):
                self.update_user_xp(interaction.user.id, xp_earned, task_details)
                
                # Get updated user stats
                updated_user = self.get_user(interaction.user.id, interaction.user.name)
                rank = self.get_user_rank(interaction.user.id)
                
                # Create success embed
                embed = discord.Embed(
                    title="✅ Task Logged Successfully!",
                    color=discord.Color.green()
                )
                
                embed.add_field(name="📝 Task Details", value=task_details[:200], inline=False)
                embed.add_field(name="🏷️ Category", value=category.capitalize(), inline=True)
                embed.add_field(name="💎 XP Earned", value=f"+{xp_earned}", inline=True)
                embed.add_field(name="📊 New Total XP", value=str(updated_user['xp']), inline=True)
                embed.add_field(name="⚔️ Level", value=str(updated_user['level']), inline=True)
                embed.add_field(name="🏆 Rank", value=f"#{rank}" if rank else "N/A", inline=True)
                
                embed.set_footer(text=f"Logged by {interaction.user.display_name}")
                embed.set_thumbnail(url=interaction.user.avatar.url if interaction.user.avatar else None)
                
                await interaction.followup.send(embed=embed)
            else:
                await interaction.followup.send("❌ Failed to log task. Please try again.", ephemeral=True)
        
        @self.bot.tree.command(name="leaderboard", description="View the top 10 learners")
        async def leaderboard_slash(interaction: discord.Interaction):
            """Handle the /leaderboard slash command"""
            await interaction.response.defer()
            
            leaderboard_data = self.get_leaderboard(10)
            
            if not leaderboard_data:
                embed = discord.Embed(
                    title="🏆 Leaderboard",
                    description="No learners found yet. Start logging your tasks!",
                    color=discord.Color.gold()
                )
                await interaction.followup.send(embed=embed)
                return
            
            # Create formatted table
            embed = discord.Embed(
                title="🏆 CyberBot Leaderboard - Top 10",
                description="Top learners by XP",
                color=discord.Color.gold()
            )
            
            # Create table-like display
            table_content = "```\n"
            table_content += f"{'Rank':<6} {'Username':<20} {'Level':<8} {'XP':<10} {'Tasks':<8}\n"
            table_content += "-" * 60 + "\n"
            
            for i, user in enumerate(leaderboard_data, 1):
                medal = ""
                if i == 1:
                    medal = "🥇"
                elif i == 2:
                    medal = "🥈"
                elif i == 3:
                    medal = "🥉"
                else:
                    medal = f"{i:2d}."
                
                username = user['username'][:18] + ".." if len(user['username']) > 20 else user['username']
                table_content += f"{medal:<6} {username:<20} {user['level']:<8} {user['xp']:<10} {user['task_count']:<8}\n"
            
            table_content += "```"
            
            embed.description = table_content
            embed.set_footer(text="Updated in real-time • Log your progress with /log")
            
            await interaction.followup.send(embed=embed)
        
        @self.bot.tree.command(name="profile", description="View your CyberBot profile")
        async def profile_slash(interaction: discord.Interaction):
            """Handle the /profile slash command"""
            await interaction.response.defer()
            
            # Get user data
            user = self.get_user(interaction.user.id, interaction.user.name)
            if not user:
                await interaction.followup.send("❌ Profile not found.", ephemeral=True)
                return
            
            # Get user rank
            rank = self.get_user_rank(interaction.user.id)
            
            # Calculate XP to next level
            current_level_xp = (user['level'] - 1) * 100
            next_level_xp = user['level'] * 100
            xp_to_next = next_level_xp - user['xp']
            progress = ((user['xp'] - current_level_xp) / 100) * 100
            
            # Get task statistics
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM tasks WHERE user_id = ?", (interaction.user.id,))
            task_count = cursor.fetchone()[0]
            conn.close()
            
            # Create profile embed
            embed = discord.Embed(
                title=f"👤 {user['username']}'s Profile",
                color=discord.Color.purple()
            )
            
            embed.set_thumbnail(url=interaction.user.avatar.url if interaction.user.avatar else None)
            
            embed.add_field(name="⚔️ Level", value=str(user['level']), inline=True)
            embed.add_field(name="💎 Total XP", value=str(user['xp']), inline=True)
            embed.add_field(name="🏆 Rank", value=f"#{rank}" if rank else "N/A", inline=True)
            
            embed.add_field(name="📚 Tasks Completed", value=str(task_count), inline=True)
            embed.add_field(name="🎯 XP to Next Level", value=str(xp_to_next), inline=True)
            
            # Progress bar
            progress_bar = "█" * int(progress // 10) + "░" * (10 - int(progress // 10))
            embed.add_field(
                name="📈 Level Progress",
                value=f"`{progress_bar}` {progress:.1f}%",
                inline=False
            )
            
            if user['last_task']:
                embed.add_field(name="📝 Last Task", value=user['last_task'][:100], inline=False)
            
            embed.set_footer(text=f"Member since {user['created_at'][:10]}")
            
            await interaction.followup.send(embed=embed)
