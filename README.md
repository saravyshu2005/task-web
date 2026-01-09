# 🕰️ TaskFlow - Time Travel Timeline Manager

A revolutionary time travel-themed to-do list application built with Python Flask, where users manage tasks across **Past**, **Present**, and **Future** timelines while earning temporal energy, growing timeline trees, and unlocking cosmic rewards!

## ✨ Unique Time Travel Features

### 🌟 Core Timeline System
- **Past Timeline (🕰️)** - Reflection, learning, and wisdom from yesterday
- **Present Timeline (⚡)** - Mindful action and current moment focus  
- **Future Timeline (🔮)** - Goal setting, planning, and tomorrow's preparation

### 🎮 Gamification & Rewards
- **Temporal Energy Points** - Earn 10-15 points per completed task
- **Timeline Tree Growth** - Watch your tree evolve from 🌱 to 🏛️
- **Daily Streak System** - Build consecutive days across timelines
- **Achievement Badges** - Unlock temporal mastery milestones
- **Timeline Balance Tracking** - Master all three temporal dimensions

### 🎲 Interactive Features
- **Growth Booster Spinner** - Spin for random rewards like double points, streak protection, and motivational messages
- **AI Temporal Guide** - Chat with your wise AI companion for timeline-specific task suggestions
- **Temporal Dice Surprise** - Roll cosmic dice to discover tasks from any timeline
- **Timeline Decision Helper** - Let cosmic forces choose between your options
- **Monthly Timeline Planning** - Organize tasks by month across all timelines

### 🛡️ Special Temporal Powers
- **Double Points Multiplier** - Next task completion gives 2x energy
- **Streak Protection Shield** - Protects your streak for one missed day
- **Chronos Blessing** - Accelerated timeline tree growth
- **Temporal Wisdom Messages** - Inspirational quotes from across time

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation & Setup
```bash
# Navigate to project directory
cd taskflow-time-travel

# Install required packages
pip install -r requirements.txt

# Start the Flask application
python app.py
```

### Access Your Timeline
1. Open browser to `http://localhost:5000`
2. Click "Join the Timeline" to register
3. Create your temporal identity and timeline key
4. Begin your journey across past, present, and future!

## 🎯 How to Use TaskFlow Timeline

### 🏠 Timeline Hub (Dashboard)
Your central command center showing:
- **Temporal Energy** - Your accumulated points across all timelines
- **Timeline Streak** - Consecutive days of task completion
- **Timeline Tree** - Visual representation of your growth
- **Timeline Balance** - Distribution across Past/Present/Future
- **Task Organization** - Tabs for All, Past, Present, Future tasks

### ➕ Adding Timeline Tasks
1. **Choose Timeline**: Past (reflection), Present (action), or Future (planning)
2. **Set Priority**: Low 🕰️, Medium ⚡, or High 🔮
3. **Add Due Date**: For monthly timeline organization
4. **Complete Tasks**: Click ✅ to earn temporal energy and grow your tree

### 🎰 Growth Booster Spinner
**Location**: Navigation → Growth Booster
**Purpose**: Spin the cosmic wheel for instant rewards!

**Possible Rewards**:
- ⚡ +10-25 Temporal Energy Points
- 🌱 Accelerated Timeline Tree Growth  
- ✨ Double Points for Next Task
- 🛡️ Streak Protection Shield
- 💫 Motivational Temporal Wisdom

**How to Use**:
1. Click "Spin the Temporal Wheel!"
2. Watch the cosmic wheel spin through 8 reward zones
3. Receive instant temporal rewards
4. Spin again anytime for more cosmic gifts!

### 🤖 AI Temporal Guide
**Location**: Navigation → AI Temporal Guide
**Purpose**: Your wise companion across all timelines

**Capabilities**:
- Timeline-specific task suggestions
- Productivity and motivation advice
- Help with temporal blocks and challenges
- Guidance on achieving timeline balance

**Quick Questions**:
- "I need past wisdom" → Get reflection tasks
- "Help me focus on present" → Get mindful action tasks  
- "I want to plan my future" → Get goal-setting tasks
- "I feel stuck in my timeline" → Get unsticking advice
- "Give me motivation" → Get temporal inspiration

### 🎲 Temporal Dice Surprise
**Location**: Navigation → Temporal Dice
**Purpose**: Discover surprise tasks from any timeline

**How It Works**:
1. Choose your timeline: Past 🕰️, Present ⚡, or Future 🔮
2. Watch the cosmic dice roll through dimensions
3. Receive a surprise task from your chosen timeline
4. Add it directly to your task list or roll again

**Timeline Types**:
- **Past**: Reflection, memory documentation, learning from experience
- **Present**: Mindful actions, current priorities, present awareness
- **Future**: Goal setting, skill development, vision creation

### ⚖️ Timeline Decision Helper
**Location**: Navigation → Timeline Decisions
**Purpose**: Let cosmic forces guide your choices

**Usage**:
1. Add 2+ options you're considering
2. Click "Let Timeline Decide!"
3. Receive cosmic guidance with temporal reasoning
4. Use example scenarios or create your own

### 📅 Monthly Timeline Planning
**Location**: Navigation → Monthly Timeline
**Purpose**: Organize tasks by month across all timelines

**Features**:
- View tasks grouped by month and timeline
- Tabs for All, Past, Present, Future within each month
- Timeline balance visualization per month
- Temporal planning tips and best practices

### 🏆 Temporal Score & Achievements
**Location**: Navigation → Temporal Score
**Purpose**: Track your journey and unlock achievements

**Stats Tracked**:
- **Temporal Energy**: Total points earned
- **Timeline Streak**: Consecutive days active
- **Tasks Completed**: Total temporal achievements
- **Timeline Tree Level**: Growth progression
- **Timeline Balance**: Distribution across timelines

**Achievement Badges**:
- 🏆 **First Timeline Step**: Complete your first task
- 🔥 **Temporal Consistency**: Maintain 7+ day streak
- ⚡ **Energy Master**: Reach 100+ temporal energy
- 👑 **Timeline Master**: Balance all three timelines

## 🔧 Advanced Features

### 🌐 MCP Server Integration
TaskFlow includes a Model Context Protocol server for extensibility:

```bash
# Run the temporal MCP server
python mcp_server.py
```

**MCP Capabilities**:
- Get timeline tasks across past/present/future
- Add temporal tasks to specific timelines
- Complete tasks and update temporal stats
- Spin growth booster rewards
- Analyze timeline balance

**Example MCP Usage**:
```bash
# Get all timeline tasks for a user
echo '{"method": "get_timeline_tasks", "params": {"user_id": "user123", "timeline": "all"}}' | python mcp_server.py

# Add a future timeline task
echo '{"method": "add_temporal_task", "params": {"user_id": "user123", "title": "Plan vacation", "timeline": "future"}}' | python mcp_server.py
```

### 🎨 Timeline Theme Customization
The time travel theme uses CSS custom properties in `templates/base.html`:
```css
:root {
    --past-gold: #d4af37;
    --present-blue: #4a90e2;
    --future-purple: #8a2be2;
    --temporal-gradient: linear-gradient(135deg, var(--past-gold) 0%, var(--present-blue) 50%, var(--future-purple) 100%);
}
```

### 📊 Timeline Balance System
TaskFlow tracks your balance across all three timelines:
- **Optimal Balance**: 33% Past, 33% Present, 33% Future
- **Balance Rewards**: Bonus points for maintaining timeline harmony
- **Master Achievement**: Unlock by completing 5+ tasks in each timeline

## 📁 Project Structure

```
taskflow-time-travel/
├── app.py                          # Main Flask application with temporal logic
├── mcp_server.py                   # Time Travel MCP server
├── requirements.txt                # Python dependencies
├── README.md                       # This comprehensive guide
└── templates/                      # HTML templates with time travel theme
    ├── base.html                   # Base template with temporal styling
    ├── index.html                  # Timeline Hub dashboard
    ├── login.html                  # Timeline entry portal
    ├── register.html               # Timeline registration
    ├── growth_booster.html         # Cosmic reward spinner
    ├── ai_temporal_helper.html     # AI guide interface
    ├── dice_surprise.html          # Temporal dice roller
    ├── decision_helper.html        # Cosmic decision maker
    ├── score_timeline.html         # Achievements & progress
    ├── monthly_timeline.html       # Monthly planning view
    └── task_card.html              # Reusable task component
```

## 🎭 Timeline Philosophy

### 🕰️ Past Timeline - Wisdom from Yesterday
- **Purpose**: Learn from experience, heal old wounds, document memories
- **Sample Tasks**: "Reflect on a past mistake", "Write about childhood", "Forgive old grudges"
- **Energy**: Gain wisdom and closure from yesterday's experiences
- **Color Theme**: Golden (#d4af37) representing the treasure of experience

### ⚡ Present Timeline - Power of Now  
- **Purpose**: Take mindful action, focus on current priorities, live consciously
- **Sample Tasks**: "Practice meditation", "Complete priority project", "Connect with loved ones"
- **Energy**: Harness the immediate power available in this moment
- **Color Theme**: Blue (#4a90e2) representing the clarity of present awareness

### 🔮 Future Timeline - Dreams of Tomorrow
- **Purpose**: Set goals, plan ahead, invest in tomorrow's possibilities
- **Sample Tasks**: "Set career goals", "Plan dream vacation", "Learn new skill"
- **Energy**: Shape tomorrow through today's intentional choices
- **Color Theme**: Purple (#8a2be2) representing the mystery and potential of the future

## 🛠️ Troubleshooting

### Common Issues

1. **Port Already in Use**
   ```bash
   # Use a different port
   export FLASK_RUN_PORT=5001
   python app.py
   ```

2. **Module Not Found**
   ```bash
   # Ensure requirements are installed
   pip install -r requirements.txt
   ```

3. **Timeline Tree Not Growing**
   - Complete more tasks to gain plant growth points
   - Each task gives +8 growth points
   - Tree levels up every 100 points

4. **Streak Not Updating**
   - Complete at least one task per day
   - Streak resets if you miss a day (unless protected)
   - Use Growth Booster to get streak protection

### Browser Compatibility
- Works best in modern browsers (Chrome, Firefox, Safari, Edge)
- Requires JavaScript for interactive features
- Mobile-responsive design for phones and tablets

## 🌟 Pro Tips for Timeline Mastery

### 🎯 Achieving Timeline Balance
1. **Daily Practice**: Try to complete at least one task from each timeline daily
2. **Weekly Review**: Check your timeline balance weekly and adjust
3. **Monthly Planning**: Use the monthly view to plan balanced temporal goals
4. **Growth Booster**: Spin regularly for balance-boosting rewards

### ⚡ Maximizing Temporal Energy
1. **Streak Building**: Maintain daily completion streaks for bonus energy
2. **Double Points**: Use Growth Booster to get double point multipliers
3. **High Priority**: Focus on high-priority tasks for maximum impact
4. **Timeline Variety**: Complete tasks across all timelines for balance bonuses

### 🌱 Growing Your Timeline Tree
1. **Consistent Completion**: Every completed task adds +8 growth points
2. **Growth Boosters**: Spin for accelerated growth rewards
3. **Timeline Balance**: Balanced completion across timelines boosts growth
4. **Daily Habits**: Small daily tasks compound into major tree growth

### 🤖 Using the AI Temporal Guide
1. **Specific Questions**: Ask about specific timelines for targeted advice
2. **Mood-Based**: Tell the AI how you're feeling for personalized suggestions
3. **Stuck Moments**: Use when you're unsure what to do next
4. **Motivation**: Ask for inspiration when energy is low

## 🎉 Advanced Gameplay

### 🏆 Achievement Hunting
- **First Timeline Step**: Complete your very first task
- **Temporal Consistency**: Build a 7+ day streak
- **Energy Master**: Accumulate 100+ temporal energy points
- **Timeline Master**: Complete 5+ tasks in each timeline
- **Tree Guardian**: Grow your timeline tree to level 3+

### 🎰 Growth Booster Strategy
- **Daily Spins**: Use the Growth Booster daily for consistent rewards
- **Strategic Timing**: Spin before completing high-value tasks for double points
- **Streak Protection**: Save streak shields for busy periods
- **Motivation Boost**: Spin when you need temporal wisdom and inspiration

### 📈 Timeline Optimization
- **Morning Reflection**: Start days with Past timeline tasks
- **Midday Action**: Focus on Present timeline during peak energy
- **Evening Planning**: End days with Future timeline preparation
- **Weekend Balance**: Use weekends to balance any timeline deficits

## 🤝 Contributing & Customization

### Adding New Timeline Tasks
Edit the task databases in `app.py`:
```python
past_tasks = [
    'Your new past reflection task',
    # Add more past tasks...
]

present_tasks = [
    'Your new present action task', 
    # Add more present tasks...
]

future_tasks = [
    'Your new future planning task',
    # Add more future tasks...
]
```

### Creating New Growth Booster Rewards
Add to the `booster_rewards` list in `app.py`:
```python
booster_rewards.append({
    'type': 'your_reward_type',
    'value': 20,
    'message': '🌟 Your custom reward message!'
})
```

### Customizing AI Responses
Update the `ai_responses` dictionary in `app.py`:
```python
ai_responses['your_keyword'] = 'Your custom AI response for this keyword'
```

## 📄 License

This project is open source and available under the MIT License.

## 🎊 Final Words

TaskFlow isn't just a to-do list—it's a temporal journey across past, present, and future. Every task you complete sends positive energy across all timelines, every streak you build strengthens your temporal mastery, and every spin of the Growth Booster connects you to cosmic forces of productivity and growth.

Remember: **The past teaches, the present acts, and the future dreams. Master all three timelines to unlock your full temporal potential!** 🕰️⚡🔮

---

**Happy Time Traveling!** 🚀✨

*May your timeline tree grow tall, your temporal energy flow strong, and your cosmic rewards be abundant!*