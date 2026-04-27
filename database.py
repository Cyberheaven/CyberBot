import psycopg2
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

class DatabaseManager:
    def __init__(self):
        self.conn = None
        self.cursor = None
        self.connect()
        self.create_tables()
    
    def connect(self):
        try:
            self.conn = psycopg2.connect(
                host=os.getenv('DB_HOST', 'localhost'),
                database=os.getenv('DB_NAME', 'cyberbot'),
                user=os.getenv('DB_USER', 'postgres'),
                password=os.getenv('DB_PASSWORD'),
                port=os.getenv('DB_PORT', '5432')
            )
            self.cursor = self.conn.cursor()
            print("Database connection successful")
        except Exception as e:
            print(f"Database connection failed: {e}")
            raise
    
    def create_tables(self):
        try:
            # Users table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    user_id BIGINT PRIMARY KEY,
                    username VARCHAR(100) NOT NULL,
                    points INTEGER DEFAULT 0,
                    completed_tasks INTEGER DEFAULT 0,
                    learning_path VARCHAR(50) DEFAULT 'General',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_active TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Tasks table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id SERIAL PRIMARY KEY,
                    user_id BIGINT REFERENCES users(user_id),
                    task_name VARCHAR(200) NOT NULL,
                    category VARCHAR(50) NOT NULL,
                    points_awarded INTEGER DEFAULT 50,
                    completed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create indexes for better performance
            self.cursor.execute("CREATE INDEX IF NOT EXISTS idx_users_points ON users (points DESC)")
            self.cursor.execute("CREATE INDEX IF NOT EXISTS idx_tasks_user_id ON tasks (user_id)")
            self.cursor.execute("CREATE INDEX IF NOT EXISTS idx_tasks_category ON tasks (category)")
            
            self.conn.commit()
            print("Tables created successfully")
        except Exception as e:
            print(f"Error creating tables: {e}")
            self.conn.rollback()
            raise
    
    def get_or_create_user(self, user_id, username):
        try:
            self.cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
            user = self.cursor.fetchone()
            
            if not user:
                self.cursor.execute("""
                    INSERT INTO users (user_id, username) 
                    VALUES (%s, %s)
                """, (user_id, username))
                self.conn.commit()
                return True
            else:
                # Update last active time
                self.cursor.execute("""
                    UPDATE users SET last_active = CURRENT_TIMESTAMP 
                    WHERE user_id = %s
                """, (user_id,))
                self.conn.commit()
                return False
        except Exception as e:
            print(f"Error in get_or_create_user: {e}")
            self.conn.rollback()
            return False
    
    def add_task(self, user_id, task_name, category):
        try:
            self.cursor.execute("""
                INSERT INTO tasks (user_id, task_name, category)
                VALUES (%s, %s, %s)
            """, (user_id, task_name, category))
            
            self.cursor.execute("""
                UPDATE users 
                SET points = points + 50, completed_tasks = completed_tasks + 1
                WHERE user_id = %s
            """, (user_id,))
            
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Error adding task: {e}")
            self.conn.rollback()
            return False
    
    def get_user_stats(self, user_id):
        try:
            self.cursor.execute("""
                SELECT username, points, completed_tasks, learning_path,
                       (SELECT COUNT(*) FROM tasks WHERE user_id = %s) as total_tasks
                FROM users 
                WHERE user_id = %s
            """, (user_id, user_id))
            
            result = self.cursor.fetchone()
            if result:
                return {
                    'username': result[0],
                    'points': result[1],
                    'completed_tasks': result[2],
                    'learning_path': result[3],
                    'total_tasks': result[4]
                }
            return None
        except Exception as e:
            print(f"Error getting user stats: {e}")
            return None
    
    def get_leaderboard(self, limit=10):
        try:
            self.cursor.execute("""
                SELECT username, points, completed_tasks, learning_path
                FROM users 
                ORDER BY points DESC, completed_tasks DESC
                LIMIT %s
            """, (limit,))
            
            results = self.cursor.fetchall()
            return [
                {
                    'username': row[0],
                    'points': row[1],
                    'completed_tasks': row[2],
                    'learning_path': row[3]
                }
                for row in results
            ]
        except Exception as e:
            print(f"Error getting leaderboard: {e}")
            return []
    
    def get_user_rank(self, user_id):
        try:
            self.cursor.execute("""
                SELECT COUNT(*) + 1 
                FROM users 
                WHERE points > (SELECT points FROM users WHERE user_id = %s)
            """, (user_id,))
            
            rank = self.cursor.fetchone()[0]
            return rank
        except Exception as e:
            print(f"Error getting user rank: {e}")
            return None
    
    def set_learning_path(self, user_id, path):
        try:
            self.cursor.execute("""
                UPDATE users 
                SET learning_path = %s
                WHERE user_id = %s
            """, (path, user_id))
            
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Error setting learning path: {e}")
            self.conn.rollback()
            return False
    
    def get_user_tasks_by_category(self, user_id):
        try:
            self.cursor.execute("""
                SELECT category, COUNT(*) as task_count
                FROM tasks 
                WHERE user_id = %s
                GROUP BY category
                ORDER BY task_count DESC
            """, (user_id,))
            
            results = self.cursor.fetchall()
            return dict(results)
        except Exception as e:
            print(f"Error getting user tasks by category: {e}")
            return {}
    
    def close(self):
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
