# CyberBot Shadow Learning System

A comprehensive gamified learning system that tracks your study progress through XP and Shadow levels.

## Commands

### `/log-study [topic] [duration]`
Log your study sessions and earn XP based on duration.

**Usage Examples:**
- `!log-study "Network Security" 45`
- `!log-study "Python Programming" 120`
- `!log-study "Linux Commands" 30`

**XP Calculation:**
- 1 XP per minute of study
- Bonus +10 XP for 30+ minute sessions
- Bonus +20 XP for 60+ minute sessions

### `/profile`
Display your personal Shadow profile with comprehensive stats.

**Shows:**
- Current Shadow level and progress
- Total XP and rank
- Study session statistics
- Average session duration
- Learning path focus
- Visual progress bar to next level

### `/leaderboard`
View the top 10 Shadow learners in the server.

**Features:**
- Real-time ranking by XP
- Shadow level display for each user
- Study session count
- Current learning path
- Medal indicators for top 3

## Shadow Level System

Progress through 8 Shadow levels based on accumulated XP:

| Level | Name | XP Range | Description |
|-------|------|----------|-------------|
| 1 | Shadow Initiate | 0-99 XP | Beginning your journey |
| 2 | Shadow Apprentice | 100-249 XP | Learning the basics |
| 3 | Shadow Adept | 250-499 XP | Gaining proficiency |
| 4 | Shadow Expert | 500-999 XP | Advanced skills |
| 5 | Shadow Master | 1000-1999 XP | Mastery achieved |
| 6 | Shadow Elite | 2000-3499 XP | Elite status |
| 7 | Shadow Legend | 3500-4999 XP | Legendary learner |
| 8 | Shadow Immortal | 5000+ XP | Immortal status |

## Database Schema

### ashborn_users Table
- `user_id`: Discord user ID (Primary Key)
- `username`: Discord username
- `total_xp`: Cumulative XP earned
- `study_sessions`: Number of logged sessions
- `total_study_time`: Total minutes studied
- `learning_path`: Current focus area
- `created_at`: Account creation timestamp
- `last_study`: Last activity timestamp

### study_sessions Table
- `id`: Session ID (Primary Key)
- `user_id`: Discord user ID (Foreign Key)
- `topic`: Study topic description
- `duration`: Session duration in minutes
- `xp_gained`: XP awarded for session
- `session_date`: Timestamp of session

## Features

### XP System
- **Base XP**: 1 XP per minute
- **Session Bonuses**: Extra XP for longer sessions
- **Level Progression**: Visual progress bars
- **Rank Tracking**: Real-time leaderboard position

### Statistics Tracking
- **Session History**: Complete log of all study sessions
- **Time Analytics**: Total and average study time
- **Category Tracking**: Topic-based organization
- **Activity Monitoring**: Last study timestamp

### Social Features
- **Leaderboard**: Competitive ranking system
- **Profile Display**: Personal achievement showcase
- **Shadow Levels**: Gamified progression system
- **Learning Paths**: Focus area specialization

## Setup Instructions

1. **Database Setup**: Ensure PostgreSQL is running and configured in `.env`
2. **Install Dependencies**: `pip install -r requirements.txt`
3. **Configure Environment**: Copy `.env.example` to `.env` and fill in details
4. **Run Bot**: `python bot.py`

## Usage Tips

- **Consistent Logging**: Log sessions regularly to maintain streak
- **Longer Sessions**: Aim for 30+ minute sessions for bonus XP
- **Topic Variety**: Track different subjects to see progress
- **Goal Setting**: Use Shadow levels as motivation targets

## Example Session

```
User: !log-study "Cryptography Basics" 45

Bot: ✅ Study Session Logged!
     Topic: Cryptography Basics
     Duration: 45 minutes
     XP Gained: 55 (45 + 10 bonus)
     
     📊 Updated Stats
     Total XP: 255
     Shadow Level: Shadow Adept
```

## Troubleshooting

- **Database Connection**: Check PostgreSQL credentials in `.env`
- **Command Not Found**: Ensure ashborn.py is loaded in bot.py
- **XP Not Awarding**: Verify database tables exist and user is created
- **Leaderboard Empty**: Users need to log study sessions first
