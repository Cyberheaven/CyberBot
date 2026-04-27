# CyberBot

A comprehensive learning tracking system for your Discord bot that gamifies educational progress with PostgreSQL integration.

## Features

- **Task Tracking**: Log completed tasks and earn points
- **Statistics**: View personal progress, rank, and achievements
- **Leaderboard**: Compete with other learners on the server
- **Learning Paths**: Focus your learning in specific areas
- **Category Tracking**: Monitor progress across different skill areas

## Commands

### `!track [task_name] [category]`
Track a completed task and earn 50 points.
- **Example**: `!track "Complete Python basics" "Programming"`
- **Awards**: 50 points per task

### `!stats`
Display your personal learning progress including:
- Current rank on the leaderboard
- Total points earned
- Number of completed tasks
- Current learning path
- Task breakdown by category

### `!leaderboard`
Show the top 10 learners in the server with their:
- Username and rank
- Total points
- Completed tasks count
- Learning path focus

### `!setpath [path]`
Set your learning path focus. Available paths:
- Cybersecurity
- Linux Dev
- Networking
- Cloud Computing
- Web Development
- General

## Setup Instructions

### 1. Database Setup

First, set up your PostgreSQL database:

```bash
# Install dependencies
pip install -r requirements.txt

# Create .env file from template
cp .env.example .env

# Edit .env with your database credentials
# Then run the setup script
python setup_database.py
```

### 2. Environment Variables

Create a `.env` file with the following variables:

```env
DISCORD-TOKEN=your_discord_bot_token_here
DB_HOST=localhost
DB_PORT=5432
DB_NAME=cyberbot
DB_USER=postgres
DB_PASSWORD=your_database_password_here
```

### 3. Run the Bot

```bash
python bot.py
```

## Database Schema

### Users Table
- `user_id`: Discord user ID (Primary Key)
- `username`: Discord username
- `points`: Total points earned
- `completed_tasks`: Number of completed tasks
- `learning_path`: Current learning focus
- `created_at`: Account creation timestamp
- `last_active`: Last activity timestamp

### Tasks Table
- `id`: Task ID (Primary Key)
- `user_id`: Discord user ID (Foreign Key)
- `task_name`: Description of the task
- `category`: Task category
- `points_awarded`: Points earned (default: 50)
- `completed_at`: Completion timestamp

## Security Features

- Environment variables for sensitive data
- Input validation and error handling
- SQL injection prevention with parameterized queries
- Automatic database connection cleanup

## Dependencies

- `discord.py==2.3.2`: Discord bot framework
- `psycopg2-binary==2.9.7`: PostgreSQL adapter
- `python-dotenv==1.0.0`: Environment variable management

## Usage Examples

```
!track "Completed Network+ Module 1" "Networking"
!stats
!leaderboard
!setpath "Cybersecurity"
```

## Troubleshooting

1. **Database Connection Error**: Check your PostgreSQL server is running and credentials are correct
2. **Permission Error**: Ensure your Discord bot has necessary permissions in the server
3. **Command Not Found**: Verify the bot has loaded the CyberBot commands cog successfully

## Contributing

Feel free to extend the module with additional features like:
- Achievement badges
- Streak tracking
- Custom point values per category
- Study group functionality
- Progress analytics
