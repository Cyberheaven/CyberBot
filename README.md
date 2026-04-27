# CyberBot

A comprehensive Discord bot for IT learning and gamified study tracking with AI integration.

## 🚀 Features

### 🤖 AI Assistant
- **Powered by Google Gemini 2.0 Flash** for intelligent responses
- **Slash command**: `/ask [question]` for instant AI assistance
- **Character limit handling** for long responses

### 🎮 Learning System
- **XP-based progression** with multiple categories
- **Level system** with visual progress tracking
- **Leaderboard** for competitive learning
- **Personal profiles** with detailed statistics

### 📚 Study Categories
- **Cybersecurity** (15 XP base)
- **Development** (20 XP base)
- **Linux** (18 XP base)
- **IT Support** (10 XP base)
- **Networking** (12 XP base)
- **General** (8 XP base)

## 🛠️ Commands

### Slash Commands (2026 Version)
```
/ask [question]              - Ask the AI assistant anything
/log [category] [task]       - Log completed tasks and earn XP
/leaderboard                 - View top 10 learners
/profile                     - Show your personal statistics
```

### Legacy Commands (Compatibility)
```
!track [task] [category]     - Track completed tasks
!stats                       - View personal progress
!setpath [path]              - Set learning focus
```

## 📋 Requirements

- **Python 3.8+**
- **Discord Bot Token**
- **Google Gemini API Key**
- **Windows 10/11** (optimized for)

## 🚀 Quick Start

### 1. Clone and Setup
```bash
git clone <repository-url>
cd CyberBot
```

### 2. Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Environment Configuration
```bash
copy .env.example .env
# Edit .env with your tokens and keys
```

### 5. Run the Bot
```bash
python bot_2026.py
```

## ⚙️ Configuration

### Environment Variables (.env)
```env
# Discord Bot Token
DISCORD_TOKEN=your_discord_bot_token_here

# Google Gemini AI
GEMINI_API_KEY=your_gemini_api_key_here

# Database (optional for PostgreSQL)
DB_HOST=localhost
DB_PORT=5432
DB_NAME=cyberbot
DB_USER=postgres
DB_PASSWORD=your_database_password_here
```

### Discord Bot Setup
1. **Create Application**: Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. **Create Bot**: Enable all necessary intents
3. **Get Token**: Copy bot token to `.env`
4. **Invite Bot**: Use OAuth2 URL with proper permissions

### Gemini API Setup
1. **Get API Key**: Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. **Enable API**: Ensure Gemini API is enabled
3. **Copy Key**: Add to `.env` file

## 📁 Project Structure

```
CyberBot/
├── README.md                   # This file
├── requirements.txt            # Python dependencies
├── .env.example               # Environment template
├── bot_2026.py                # Main bot (2026 version)
├── cyberbot_2026.py           # Learning system module
├── cyberbot.py                # Legacy learning system
├── cyberbot_commands.py       # Legacy commands
├── database.py                # PostgreSQL database manager
├── setup_database.py          # Database setup script
├── ashborn.db                 # SQLite database (auto-created)
├── CYBERBOT_GUIDE.md          # Learning system guide
├── CyberBot.md                # Legacy features guide
└── MIGRATION_GUIDE_2026.md    # Upgrade guide
```

## 🎯 Usage Examples

### AI Assistant
```bash
/ask "What is the difference between TCP and UDP?"
```

### Task Logging
```bash
/log "cyber" "Completed Nmap port scanning tutorial"
/log "dev" "Built a REST API with Python Flask"
/log "linux" "Learned SSH key management"
```

### View Progress
```bash
/leaderboard    # See top learners
/profile        # Your personal stats
```

## 📊 XP System

### Base XP by Category
| Category | Base XP | Description |
|----------|---------|-------------|
| Development | 20 | Programming, coding, software development |
| Linux | 18 | Linux administration, commands, scripting |
| Cybersecurity | 15 | Security concepts, ethical hacking, defense |
| Networking | 12 | Network protocols, administration, troubleshooting |
| IT Support | 10 | Help desk, troubleshooting, user support |
| General | 8 | General IT topics, soft skills, other |

### Level Progression
- **100 XP per level**
- **Visual progress bars**
- **Rank tracking**
- **Achievement badges** (planned)

## 🔧 Architecture

### 2026 Version (Recommended)
- **discord.py 2.7+** with modern slash commands
- **Google Genai SDK** for AI integration
- **SQLite database** for Windows compatibility
- **Class-based architecture** for better maintainability

### Legacy Version
- **Prefix commands** (`!command`)
- **PostgreSQL support**
- **Traditional Discord.py structure**

## 🌟 Features in Detail

### AI Integration
- **Context-aware responses**
- **Multi-turn conversations**
- **Code examples and explanations**
- **Study recommendations**

### Learning Analytics
- **Session tracking**
- **Category breakdown**
- **Progress visualization**
- **Performance metrics**

### Social Features
- **Real-time leaderboard**
- **User profiles**
- **Achievement system**
- **Study streaks** (planned)

## 🔍 Troubleshooting

### Common Issues

**Bot won't start:**
- Check `DISCORD_TOKEN` in `.env`
- Verify Discord.py version: `pip show discord.py`
- Ensure virtual environment is activated

**AI commands not working:**
- Verify `GEMINI_API_KEY` is valid
- Check internet connection
- Ensure google-genai package is installed

**Database errors:**
- Delete `ashborn.db` and restart bot
- Check write permissions in bot directory
- For PostgreSQL, verify connection settings

**Commands not appearing:**
- Wait 2-3 minutes for Discord to sync
- Check bot has `applications.commands` intent
- Verify bot has proper permissions in server

### Error Messages

**"Missing required environment variables":**
- Add missing variables to `.env` file
- Restart bot after changes

**"This command is on cooldown":**
- Wait for cooldown to expire
- Default is 5 seconds per user

**"Failed to process your question":**
- Check Gemini API quota
- Verify question length is reasonable
- Check internet connectivity

## 🚀 Deployment

### Windows Service (Advanced)
```bash
# Install as Windows service
pip install pywin32
python service_install.py
```

### Docker (Future Support)
```dockerfile
FROM python:3.9-slim
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt
CMD ["python", "bot_2026.py"]
```

## 🤝 Contributing

We welcome contributions! Please:

1. **Fork** the repository
2. **Create** a feature branch
3. **Make** your changes
4. **Test** thoroughly
5. **Submit** a pull request

### Areas for Contribution
- **New study categories**
- **Achievement system**
- **Voice channel integration**
- **Web dashboard**
- **Mobile app integration**
- **Advanced analytics**

## 📝 Changelog

### Version 2026.0
- ✅ Migrated to discord.py 2.7+
- ✅ Upgraded to Google Genai SDK
- ✅ Added slash commands
- ✅ SQLite database support
- ✅ Modern class architecture
- ✅ Enhanced error handling

### Previous Versions
- Legacy prefix command support
- PostgreSQL integration
- Basic XP system
- AI assistant integration

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Discord.py** for the excellent Discord framework
- **Google** for the Gemini AI API
- **OpenAI** for inspiration in AI integration
- **Community** for feedback and suggestions

## 📞 Support

For support, please:
1. **Check** this README and guides
2. **Search** existing issues
3. **Create** a new issue with details
4. **Join** our Discord server (link in repository)

---

**CyberBot** - Empowering IT education through gamification and AI assistance.

*Built with ❤️ for the IT community*
