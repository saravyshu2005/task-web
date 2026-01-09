"""
Time Travel MCP (Model Context Protocol) Server for TaskFlow
This demonstrates temporal task management across past, present, and future timelines
"""

import json
import sys
from typing import Dict, List, Any
from datetime import datetime

class TimeTravel_TaskFlow_MCP_Server:
    def __init__(self):
        self.tasks = {}
        self.users = {}
        self.temporal_stats = {}
        
    def handle_request(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Handle incoming temporal MCP requests"""
        method = request.get('method', '')
        params = request.get('params', {})
        
        if method == 'get_timeline_tasks':
            return self.get_timeline_tasks(params)
        elif method == 'add_temporal_task':
            return self.add_temporal_task(params)
        elif method == 'complete_timeline_task':
            return self.complete_timeline_task(params)
        elif method == 'get_temporal_stats':
            return self.get_temporal_stats(params)
        elif method == 'spin_growth_booster':
            return self.spin_growth_booster(params)
        elif method == 'get_timeline_balance':
            return self.get_timeline_balance(params)
        else:
            return {'error': f'Unknown temporal method: {method}'}
    
    def get_timeline_tasks(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Get tasks for a user across all timelines"""
        user_id = params.get('user_id')
        timeline = params.get('timeline', 'all')  # past, present, future, or all
        
        if not user_id:
            return {'error': 'user_id required for temporal access'}
        
        user_tasks = [task for task in self.tasks.values() if task.get('user_id') == user_id]
        
        if timeline != 'all':
            user_tasks = [task for task in user_tasks if task.get('timeline') == timeline]
        
        # Categorize by timeline
        timeline_tasks = {'past': [], 'present': [], 'future': []}
        for task in user_tasks:
            task_timeline = task.get('timeline', 'present')
            timeline_tasks[task_timeline].append(task)
        
        return {
            'tasks': user_tasks,
            'timeline_breakdown': timeline_tasks,
            'total_count': len(user_tasks)
        }
    
    def add_temporal_task(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Add a new task to a specific timeline"""
        required_fields = ['user_id', 'title', 'timeline']
        for field in required_fields:
            if field not in params:
                return {'error': f'{field} is required for temporal task creation'}
        
        if params['timeline'] not in ['past', 'present', 'future']:
            return {'error': 'timeline must be past, present, or future'}
        
        task_id = f"temporal_task_{len(self.tasks) + 1}"
        task = {
            'id': task_id,
            'user_id': params['user_id'],
            'title': params['title'],
            'description': params.get('description', ''),
            'timeline': params['timeline'],
            'priority': params.get('priority', 'medium'),
            'completed': False,
            'created_at': datetime.now().isoformat(),
            'due_date': params.get('due_date')
        }
        
        self.tasks[task_id] = task
        return {'success': True, 'task': task, 'message': f'Task added to {params["timeline"]} timeline'}
    
    def complete_timeline_task(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Mark a temporal task as completed and update stats"""
        task_id = params.get('task_id')
        if not task_id or task_id not in self.tasks:
            return {'error': 'Invalid temporal task_id'}
        
        task = self.tasks[task_id]
        task['completed'] = True
        task['completed_at'] = datetime.now().isoformat()
        
        user_id = task['user_id']
        timeline = task['timeline']
        
        # Update temporal stats
        if user_id not in self.temporal_stats:
            self.temporal_stats[user_id] = {
                'score': 0,
                'total_completed': 0,
                'timeline_balance': {'past': 0, 'present': 0, 'future': 0},
                'plant_level': 1,
                'plant_growth': 0
            }
        
        stats = self.temporal_stats[user_id]
        stats['score'] += 15  # Temporal energy points
        stats['total_completed'] += 1
        stats['timeline_balance'][timeline] += 1
        stats['plant_growth'] += 8
        
        # Level up timeline tree
        if stats['plant_growth'] >= 100:
            stats['plant_level'] += 1
            stats['plant_growth'] = 0
        
        return {
            'success': True, 
            'task': task, 
            'temporal_energy_gained': 15,
            'timeline_balance': stats['timeline_balance'],
            'message': f'Task completed! +15 temporal energy from {timeline} timeline'
        }
    
    def get_temporal_stats(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Get comprehensive temporal statistics for a user"""
        user_id = params.get('user_id')
        if not user_id:
            return {'error': 'user_id required for temporal stats'}
        
        user_tasks = [task for task in self.tasks.values() if task.get('user_id') == user_id]
        completed_tasks = [task for task in user_tasks if task.get('completed')]
        
        # Timeline breakdown
        timeline_stats = {'past': 0, 'present': 0, 'future': 0}
        for task in completed_tasks:
            timeline = task.get('timeline', 'present')
            timeline_stats[timeline] += 1
        
        stats = self.temporal_stats.get(user_id, {
            'score': 0,
            'total_completed': 0,
            'timeline_balance': {'past': 0, 'present': 0, 'future': 0},
            'plant_level': 1,
            'plant_growth': 0
        })
        
        # Calculate timeline balance score
        balance_values = list(stats['timeline_balance'].values())
        balance_score = min(balance_values) * 3  # Reward balanced approach
        
        return {
            'temporal_stats': stats,
            'timeline_breakdown': timeline_stats,
            'balance_score': balance_score,
            'total_tasks': len(user_tasks),
            'completion_rate': len(completed_tasks) / len(user_tasks) if user_tasks else 0,
            'temporal_mastery_level': self._calculate_mastery_level(stats)
        }
    
    def spin_growth_booster(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Simulate the Growth Booster Spinner for temporal rewards"""
        user_id = params.get('user_id')
        if not user_id:
            return {'error': 'user_id required for temporal booster'}
        
        import random
        
        rewards = [
            {'type': 'temporal_energy', 'value': 25, 'message': '⚡ Temporal Energy Surge! +25 points across all timelines!'},
            {'type': 'plant_boost', 'value': 20, 'message': '🌱 Timeline Tree Blessing! Accelerated growth!'},
            {'type': 'double_points', 'value': 1, 'message': '✨ Temporal Multiplier! Next task gives DOUBLE energy!'},
            {'type': 'timeline_wisdom', 'value': 0, 'message': '🕰️ "The past teaches, the present acts, the future dreams!" - Temporal Wisdom'},
            {'type': 'cosmic_boost', 'value': 50, 'message': '🌟 Cosmic Convergence! Massive temporal energy boost!'}
        ]
        
        reward = random.choice(rewards)
        
        # Apply reward to user stats
        if user_id not in self.temporal_stats:
            self.temporal_stats[user_id] = {
                'score': 0,
                'total_completed': 0,
                'timeline_balance': {'past': 0, 'present': 0, 'future': 0},
                'plant_level': 1,
                'plant_growth': 0
            }
        
        stats = self.temporal_stats[user_id]
        
        if reward['type'] == 'temporal_energy':
            stats['score'] += reward['value']
        elif reward['type'] == 'plant_boost':
            stats['plant_growth'] += reward['value']
        elif reward['type'] == 'cosmic_boost':
            stats['score'] += reward['value']
        
        return {
            'reward': reward,
            'updated_stats': stats,
            'spin_result': random.randint(1, 8)
        }
    
    def get_timeline_balance(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Get timeline balance analysis for a user"""
        user_id = params.get('user_id')
        if not user_id:
            return {'error': 'user_id required for timeline balance'}
        
        stats = self.temporal_stats.get(user_id, {
            'timeline_balance': {'past': 0, 'present': 0, 'future': 0}
        })
        
        balance = stats['timeline_balance']
        total = sum(balance.values())
        
        if total == 0:
            return {
                'balance': balance,
                'percentages': {'past': 0, 'present': 0, 'future': 0},
                'is_balanced': False,
                'recommendation': 'Start your temporal journey by adding tasks to all timelines!'
            }
        
        percentages = {
            timeline: round((count / total) * 100, 1) 
            for timeline, count in balance.items()
        }
        
        # Check if balanced (each timeline has at least 20% of tasks)
        is_balanced = all(pct >= 20 for pct in percentages.values())
        
        # Generate recommendation
        min_timeline = min(balance.keys(), key=lambda k: balance[k])
        recommendation = f"Consider adding more {min_timeline} timeline tasks for better temporal balance!" if not is_balanced else "Excellent temporal balance across all timelines!"
        
        return {
            'balance': balance,
            'percentages': percentages,
            'is_balanced': is_balanced,
            'recommendation': recommendation,
            'total_tasks': total
        }
    
    def _calculate_mastery_level(self, stats: Dict[str, Any]) -> str:
        """Calculate temporal mastery level based on stats"""
        score = stats.get('score', 0)
        completed = stats.get('total_completed', 0)
        plant_level = stats.get('plant_level', 1)
        
        if score >= 500 and completed >= 50 and plant_level >= 4:
            return "Temporal Master"
        elif score >= 200 and completed >= 20 and plant_level >= 3:
            return "Timeline Guardian"
        elif score >= 100 and completed >= 10 and plant_level >= 2:
            return "Temporal Apprentice"
        elif completed >= 1:
            return "Time Traveler"
        else:
            return "Temporal Novice"

def main():
    """Main temporal MCP server loop"""
    server = TimeTravel_TaskFlow_MCP_Server()
    
    print("Time Travel TaskFlow MCP Server activated. Send temporal JSON requests via stdin.")
    
    try:
        while True:
            line = sys.stdin.readline()
            if not line:
                break
            
            try:
                request = json.loads(line.strip())
                response = server.handle_request(request)
                print(json.dumps(response))
                sys.stdout.flush()
            except json.JSONDecodeError:
                print(json.dumps({'error': 'Invalid temporal JSON format'}))
                sys.stdout.flush()
            except Exception as e:
                print(json.dumps({'error': f'Temporal server error: {str(e)}'}))
                sys.stdout.flush()
                
    except KeyboardInterrupt:
        print("Temporal server shutting down...")

if __name__ == '__main__':
    main()