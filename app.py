from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from datetime import datetime, timedelta
import random
import uuid

app = Flask(__name__)
app.secret_key = 'escape-room-taskflow-secret-2024'

# In-memory storage
users = {}
tasks = {}
user_stats = {}

# Sample task databases for different timeline periods
past_tasks = [
    'Review and organize old files',
    'Complete overdue assignments',
    'Catch up on missed reading',
    'Update outdated information',
    'Finish postponed projects',
    'Review past goals and achievements',
    'Clean up digital workspace',
    'Archive completed work'
]

present_tasks = [
    'Focus on current priority task',
    'Complete today\'s scheduled work',
    'Respond to pending messages',
    'Work on active projects',
    'Handle immediate responsibilities',
    'Practice mindfulness or meditation',
    'Take care of daily routines',
    'Address current challenges'
]

future_tasks = [
    'Plan upcoming projects',
    'Set new goals and objectives',
    'Learn a new skill for growth',
    'Research future opportunities',
    'Prepare for upcoming events',
    'Invest in personal development',
    'Create long-term strategies',
    'Build habits for success'
]

# AI chatbot responses for timeline theme
ai_responses = {
    'hello': 'Welcome to TaskFlow! ⏰ I\'m your timeline assistant. Ready to organize your past, present, and future?',
    'help': 'I can help you with any questions about productivity, time management, or general topics. What would you like to know?',
    'past': 'Past timeline helps you catch up and organize! Focus on completing overdue items and reviewing achievements.',
    'present': 'Present timeline keeps you focused! Handle current priorities and daily responsibilities.',
    'future': 'Future timeline builds your success! Plan ahead, set goals, and prepare for opportunities.',
    'stuck': 'Every productive person needs help! Try the Growth Booster Spinner for motivation.',
    'motivation': 'Remember: managing your timeline leads to success! ⏳',
    'timeline': 'Each completed task moves you forward in time. Build momentum across all timelines!',
    'default': 'I\'m here to help with any questions you have! Ask me about productivity, tasks, or anything else on your mind.'
}

# Growth Booster rewards
booster_rewards = [
    {'type': 'points', 'value': 10, 'message': '⏰ Time Bonus! +10 points added to your timeline!'},
    {'type': 'points', 'value': 25, 'message': '🏆 Timeline Master! +25 points from productivity boost!'},
    {'type': 'plant_growth', 'value': 15, 'message': '🌱 Growth Accelerated! Your progress plant thrives!'},
    {'type': 'double_points', 'value': 1, 'message': '✨ Double Productivity! Next task completion gives DOUBLE points!'},
    {'type': 'streak_protection', 'value': 1, 'message': '🛡️ Timeline Shield! Your streak is protected for one day!'},
    {'type': 'motivation', 'value': 0, 'message': '💡 "Success is built one task at a time across all timelines!" - Productivity Master'},
    {'type': 'motivation', 'value': 0, 'message': '⏳ "Every moment is an opportunity to move forward!" - TaskFlow Wisdom'},
    {'type': 'motivation', 'value': 0, 'message': '🌟 "Consistency across time creates extraordinary results!" - Timeline Expert'}
]

def init_user_stats(user_id):
    if user_id not in user_stats:
        user_stats[user_id] = {
            'score': 0,
            'streak': 0,
            'last_completion': None,
            'plant_level': 1,
            'plant_growth': 0,
            'total_completed': 0,
            'timeline_balance': {'past': 0, 'present': 0, 'future': 0},
            'double_points_active': False,
            'streak_protection': False,
            'achievements': []
        }

@app.route('/')
def index():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    
    # Check if user exists
    if user_id not in users:
        session.clear()
        flash('Session expired. Please login again.')
        return redirect(url_for('login'))
    
    user_tasks = [task for task in tasks.values() if task['user_id'] == user_id]
    user_stats_data = user_stats.get(user_id, {})
    
    # Categorize tasks by timeline type
    timeline_tasks = {'past': [], 'present': [], 'future': []}
    for task in user_tasks:
        timeline_type = task.get('timeline_type', 'present')
        timeline_tasks[timeline_type].append(task)
    
    return render_template('index.html', 
                         tasks=user_tasks,
                         timeline_tasks=timeline_tasks,
                         stats=user_stats_data,
                         username=users[user_id]['username'])

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        # Check if username exists
        for user in users.values():
            if user['username'] == username:
                flash('This username is already taken!')
                return render_template('register.html')
        
        # Check if email exists
        for user in users.values():
            if user.get('email') == email:
                flash('This email is already registered!')
                return render_template('register.html')
        
        user_id = str(uuid.uuid4())
        users[user_id] = {
            'username': username,
            'email': email,
            'password': password,
            'created_at': datetime.now()
        }
        
        init_user_stats(user_id)
        session['user_id'] = user_id
        flash('Welcome to TaskFlow, puzzle solver!')
        return redirect(url_for('index'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        for user_id, user in users.items():
            if user['username'] == username and user['password'] == password:
                session['user_id'] = user_id
                init_user_stats(user_id)
                flash('Welcome back to your TaskFlow adventure!')
                return redirect(url_for('index'))
        
        flash('Invalid TaskFlow credentials!')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    flash('You have exited TaskFlow. Come back soon!')
    return redirect(url_for('login'))

@app.route('/add_task', methods=['POST'])
def add_task():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    task_id = str(uuid.uuid4())
    
    tasks[task_id] = {
        'id': task_id,
        'user_id': user_id,
        'title': request.form['title'],
        'description': request.form.get('description', ''),
        'priority': request.form.get('priority', 'medium'),
        'timeline_type': request.form.get('timeline_type', 'present'),
        'due_date': request.form.get('due_date'),
        'completed': False,
        'created_at': datetime.now(),
        'completed_at': None
    }
    
    flash('New task added to your timeline!')
    return redirect(url_for('index'))

@app.route('/complete_task/<task_id>')
def complete_task(task_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    if task_id in tasks and tasks[task_id]['user_id'] == user_id:
        task = tasks[task_id]
        task['completed'] = True
        task['completed_at'] = datetime.now()
        
        # Update user stats
        stats = user_stats[user_id]
        timeline_type = task.get('timeline_type', 'present')
        
        # Calculate points (double if booster active)
        points = 15 if stats.get('double_points_active') else 10
        stats['score'] += points
        stats['total_completed'] += 1
        stats['plant_growth'] += 8
        stats['timeline_balance'][timeline_type] += 1
        
        # Deactivate double points after use
        if stats.get('double_points_active'):
            stats['double_points_active'] = False
            flash(f'Task completed with DOUBLE POINTS! +{points} timeline points!')
        else:
            flash(f'Task completed! +{points} timeline points earned!')
        
        # Check streak
        today = datetime.now().date()
        if stats['last_completion']:
            last_date = stats['last_completion'].date()
            if last_date == today - timedelta(days=1):
                stats['streak'] += 1
            elif last_date != today:
                if not stats.get('streak_protection'):
                    stats['streak'] = 1
                else:
                    stats['streak_protection'] = False
                    flash('🛡️ Shield protected your streak!')
        else:
            stats['streak'] = 1
        
        stats['last_completion'] = datetime.now()
        
        # Level up plant
        if stats['plant_growth'] >= 100:
            stats['plant_level'] += 1
            stats['plant_growth'] = 0
            flash(f'🌱 Your progress plant grew to level {stats["plant_level"]}!')
        
        # Check for achievements
        check_achievements(user_id)
    
    return redirect(url_for('index'))

def check_achievements(user_id):
    stats = user_stats[user_id]
    achievements = stats['achievements']
    
    # First task achievement
    if stats['total_completed'] == 1 and 'first_clue' not in achievements:
        achievements.append('first_clue')
        flash('🏆 Achievement Unlocked: First Clue Solved!')
    
    # Streak achievements
    if stats['streak'] >= 7 and 'week_streak' not in achievements:
        achievements.append('week_streak')
        flash('🏆 Achievement Unlocked: Room Master!')
    
    # Score achievements
    if stats['score'] >= 100 and 'century_score' not in achievements:
        achievements.append('century_score')
        flash('🏆 Achievement Unlocked: Key Collector!')
    
    # Timeline balance achievement
    balance = stats['timeline_balance']
    if all(count >= 5 for count in balance.values()) and 'timeline_master' not in achievements:
        achievements.append('timeline_master')
        flash('🏆 Achievement Unlocked: Master of All Rooms!')

@app.route('/delete_task/<task_id>')
def delete_task(task_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    if task_id in tasks and tasks[task_id]['user_id'] == user_id:
        del tasks[task_id]
        flash('Task removed from timeline!')
    
    return redirect(url_for('index'))

@app.route('/update_task/<task_id>', methods=['GET', 'POST'])
def update_task(task_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    if task_id not in tasks or tasks[task_id]['user_id'] != user_id:
        flash('Task not found!')
        return redirect(url_for('index'))
    
    task = tasks[task_id]
    
    if request.method == 'POST':
        task['title'] = request.form['title']
        task['description'] = request.form.get('description', '')
        task['priority'] = request.form.get('priority', 'medium')
        task['timeline_type'] = request.form.get('timeline_type', 'present')
        task['due_date'] = request.form.get('due_date')
        
        flash('Task updated successfully!')
        return redirect(url_for('index'))
    
    return render_template('update_task.html', task=task)

@app.route('/monthly_plan')
def monthly_plan():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    user_tasks = [task for task in tasks.values() if task['user_id'] == user_id]
    
    # Group tasks by month and room type
    monthly_tasks = {}
    for task in user_tasks:
        if task['due_date']:
            try:
                due_date = datetime.strptime(task['due_date'], '%Y-%m-%d')
                month_key = due_date.strftime('%Y-%m')
                if month_key not in monthly_tasks:
                    monthly_tasks[month_key] = {'past': [], 'present': [], 'future': []}
                timeline_type = task.get('timeline_type', 'present')
                monthly_tasks[month_key][timeline_type].append(task)
            except:
                pass
    
    return render_template('monthly_plan.html', monthly_tasks=monthly_tasks)

@app.route('/score')
def score():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    stats = user_stats.get(user_id, {})
    
    return render_template('score.html', stats=stats)

@app.route('/ai_helper')
def ai_helper():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    return render_template('ai_helper.html')

@app.route('/ai_chat', methods=['POST'])
def ai_chat():
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'})
    
    user_message = request.json.get('message', '').lower()
    user_id = session['user_id']
    
    # Find matching response or use default
    response = ai_responses.get('default', "I'm here to help with any questions!")
    for keyword, reply in ai_responses.items():
        if keyword in user_message:
            response = reply
            break
    
    # Add timeline-specific task suggestions
    if 'past' in user_message:
        suggested_tasks = random.sample(past_tasks, 2)
        response += f"\n\n⏮️ Past Timeline Tasks:\n• {suggested_tasks[0]}\n• {suggested_tasks[1]}"
    elif 'future' in user_message:
        suggested_tasks = random.sample(future_tasks, 2)
        response += f"\n\n⏭️ Future Timeline Tasks:\n• {suggested_tasks[0]}\n• {suggested_tasks[1]}"
    elif 'present' in user_message or 'current' in user_message:
        suggested_tasks = random.sample(present_tasks, 2)
        response += f"\n\n⏸️ Present Timeline Tasks:\n• {suggested_tasks[0]}\n• {suggested_tasks[1]}"
    
    return jsonify({'response': response})

@app.route('/decision_helper')
def decision_helper():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    return render_template('decision_helper.html')

@app.route('/make_decision', methods=['POST'])
def make_decision():
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'})
    
    options = request.json.get('options', [])
    if not options:
        return jsonify({'error': 'No options provided'})
    
    chosen = random.choice(options)
    return jsonify({
        'decision': chosen, 
        'message': f'🔐 The room master has chosen: {chosen}! This clue will lead you to success.'
    })

@app.route('/dice_surprise')
def dice_surprise():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    return render_template('dice_surprise.html')

@app.route('/roll_timeline_dice', methods=['POST'])
def roll_timeline_dice():
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'})
    
    timeline_type = request.json.get('timeline_type', 'present')
    
    if timeline_type == 'past':
        task = random.choice(past_tasks)
        return jsonify({
            'timeline_type': 'Past',
            'task': task,
            'dice': random.randint(1, 6),
            'message': '⏮️ A task from your past timeline!'
        })
    elif timeline_type == 'future':
        task = random.choice(future_tasks)
        return jsonify({
            'timeline_type': 'Future',
            'task': task,
            'dice': random.randint(1, 6),
            'message': '⏭️ A task for your future timeline!'
        })
    else:  # present
        task = random.choice(present_tasks)
        return jsonify({
            'timeline_type': 'Present',
            'task': task,
            'dice': random.randint(1, 6),
            'message': '⏸️ A task for your present timeline!'
        })

@app.route('/growth_booster')
def growth_booster():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    return render_template('growth_booster.html')

@app.route('/spin_booster', methods=['POST'])
def spin_booster():
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'})
    
    user_id = session['user_id']
    stats = user_stats[user_id]
    
    # Select random reward
    reward = random.choice(booster_rewards)
    
    # Apply reward
    if reward['type'] == 'points':
        stats['score'] += reward['value']
    elif reward['type'] == 'plant_growth':
        stats['plant_growth'] += reward['value']
        if stats['plant_growth'] >= 100:
            stats['plant_level'] += 1
            stats['plant_growth'] = 0
    elif reward['type'] == 'double_points':
        stats['double_points_active'] = True
    elif reward['type'] == 'streak_protection':
        stats['streak_protection'] = True
    
    return jsonify({
        'reward_type': reward['type'],
        'reward_value': reward['value'],
        'message': reward['message'],
        'spin_result': random.randint(1, 8)  # For spinner animation
    })

@app.route('/timeline_tasks/<timeline_type>')
def timeline_tasks(timeline_type):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    if timeline_type == 'past':
        tasks_list = past_tasks
        theme = 'Past Timeline Tasks'
        icon = '⏮️'
    elif timeline_type == 'future':
        tasks_list = future_tasks
        theme = 'Future Timeline Tasks'
        icon = '⏭️'
    else:
        tasks_list = present_tasks
        theme = 'Present Timeline Tasks'
        icon = '⏸️'
    
    return render_template('timeline_tasks.html', 
                         tasks=tasks_list, 
                         timeline_type=timeline_type,
                         theme=theme,
                         icon=icon)

@app.route('/get_timeline_task/<timeline_type>')
def get_timeline_task(timeline_type):
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'})
    
    if timeline_type == 'past':
        task = random.choice(past_tasks)
    elif timeline_type == 'future':
        task = random.choice(future_tasks)
    else:
        task = random.choice(present_tasks)
    
    return jsonify({'task': task, 'timeline_type': timeline_type})

if __name__ == '__main__':
    app.run(debug=True)