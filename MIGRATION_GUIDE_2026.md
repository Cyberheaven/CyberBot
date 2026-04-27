# CyberBot 2026 Migration Guide

## Overview

This guide covers the complete upgrade of CyberBot to 2026 standards, including modern Discord.py architecture, Google Generative AI integration, and enhanced CyberBot learning system.

## Key Changes

### Architecture Upgrade
- **From**: Legacy discord.py with prefix commands
- **To**: discord.py 2.7+ with class-based client and slash commands
- **Benefits**: Better performance, modern Discord features, improved error handling

### AI Engine Migration
- **From**: Deprecated `google-generativeai` package
- **To**: New `google-genai` SDK with client-based architecture
- **Model**: Upgraded to `gemini-2.0-flash-exp` for better performance

### Database System
- **From**: PostgreSQL-only implementation
- **To**: SQLite for Windows compatibility + PostgreSQL migration path
- **Benefits**: No external dependencies for Windows users, easy deployment

## New Features

### Slash Commands
- `/ask [question]` - AI assistant with Gemini 2.0 Flash
- `/log [category] [task_details]` - Task logging with XP system
- `/leaderboard` - Top 10 learners display
- `/profile` - Personal statistics and progress

### Enhanced CyberBot System
- **XP Multipliers**: Different categories award different XP
  - Cyber: 15 XP base
  - Dev: 20 XP base
  - Linux: 18 XP base
  - IT: 10 XP base
  - Network: 12 XP base
  - General: 8 XP base
- **Level System**: 100 XP per level with progress tracking
- **Formatted Leaderboard**: Table display with rank indicators

## Setup Instructions

### 1. Environment Setup
```bash
# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Environment Configuration
Copy `.env.example` to `.env` and configure:
```env
DISCORD_TOKEN=your_discord_bot_token_here
GEMINI_API_KEY=your_gemini_api_key_here
```

### 3. Database Initialization
The SQLite database (`ashborn.db`) is created automatically on first run.

### 4. Running the Bot
```bash
python bot_2026.py
```

## File Structure

```
CyberBot/
├── bot_2026.py              # Main bot file with new architecture
├── cyberbot_2026.py         # Enhanced CyberBot learning system
├── requirements.txt         # Updated dependencies
├── .env.example            # Environment variables template
├── ashborn.db              # SQLite database (auto-created)
└── MIGRATION_GUIDE_2026.md # This guide
```

## API Changes

### Discord Commands
**Old (Prefix Commands):**
```
!ask question
!track task category
!stats
!leaderboard
```

**New (Slash Commands):**
```
/ask question
/log category task_details
/profile
/leaderboard
```

### Google AI Integration
**Old:**
```python
import google.generativeai as genai
genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-pro')
response = model.generate_content(prompt)
```

**New:**
```python
import google.generativeai as genai
client = genai.Client(api_key=api_key)
response = client.models.generate_content(
    model="gemini-2.0-flash-exp",
    contents=prompt
)
```

## Migration Checklist

### Pre-Migration
- [ ] Backup existing database (if using PostgreSQL)
- [ ] Note down current user XP and levels
- [ ] Get Gemini API key from Google AI Studio

### Post-Migration
- [ ] Test all slash commands
- [ ] Verify AI responses work correctly
- [ ] Check CyberBot XP calculations
- [ ] Confirm leaderboard displays properly

## Troubleshooting

### Common Issues

**Bot doesn't start:**
- Check `DISCORD_TOKEN` in `.env`
- Verify discord.py version: `pip show discord.py`

**AI commands not working:**
- Verify `GEMINI_API_KEY` is valid
- Check internet connection
- Ensure google-genai package is installed

**CyberBot database errors:**
- Delete `ashborn.db` and restart bot
- Check write permissions in bot directory
- Verify SQLite3 is available

**Slash commands not appearing:**
- Wait 2-3 minutes for Discord to sync
- Check bot has applications.commands intent
- Verify `setup_hook()` is called correctly

### Error Messages

**"Missing required environment variables":**
- Add missing variables to `.env` file
- Restart bot after changes

**"This command is on cooldown":**
- Wait for cooldown to expire
- Default cooldown is 5 seconds per user

**"Failed to process your question":**
- Check Gemini API quota
- Verify question length is reasonable
- Check internet connectivity

## Performance Improvements

### Discord.py 2.7+ Benefits
- **Faster command processing**: Slash commands are more efficient
- **Better error handling**: Comprehensive error catching
- **Modern features**: Support for latest Discord features
- **Improved memory usage**: More efficient resource management

### SQLite Advantages
- **No external dependencies**: Works out of the box on Windows
- **Faster queries**: Local database is quicker than network calls
- **Easy backup**: Single file database
- **Migration ready**: Easy to export to PostgreSQL later

## Future Considerations

### PostgreSQL Migration Path
When ready to scale up:
```python
# In ashborn_2026.py, replace SQLite connection with:
import psycopg2
conn = psycopg2.connect(
    host=os.getenv('DB_HOST'),
    database=os.getenv('DB_NAME'),
    user=os.getenv('DB_USER'),
    password=os.getenv('DB_PASSWORD')
)
```

### Additional Features to Consider
- Voice channel integration
- File upload handling
- Web dashboard for statistics
- API integration with external learning platforms
- Automated task suggestions based on user history

## Support

For issues with the migration:
1. Check this guide first
2. Review error logs carefully
3. Verify all environment variables are set
4. Ensure all dependencies are installed correctly

The new 2026 architecture provides a solid foundation for future enhancements while maintaining compatibility with Windows environments.
