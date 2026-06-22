from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import json
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# File to store todos
DATA_FILE = 'todos.json'

# Helper function to load todos from JSON file
def load_todos():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []

# Helper function to save todos to JSON file
def save_todos(todos):
    with open(DATA_FILE, 'w') as f:
        json.dump(todos, f, indent=2)

# ==================== ROUTES ====================

# 1. GET all todos
@app.route('/todos', methods=['GET'])
def get_todos():
    """Retrieve all todos"""
    todos = load_todos()
    return jsonify({
        'success': True,
        'data': todos,
        'count': len(todos)
    }), 200

# 2. GET a specific todo by ID
@app.route('/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    """Retrieve a specific todo by ID"""
    todos = load_todos()
    todo = next((t for t in todos if t['id'] == todo_id), None)
    
    if not todo:
        return jsonify({
            'success': False,
            'error': 'Todo not found'
        }), 404
    
    return jsonify({
        'success': True,
        'data': todo
    }), 200

# 3. POST - Create a new todo
@app.route('/todos', methods=['POST'])
def create_todo():
    """Create a new todo"""
    data = request.get_json()
    
    # Validation
    if not data or 'title' not in data:
        return jsonify({
            'success': False,
            'error': 'Title is required'
        }), 400
    
    todos = load_todos()
    
    # Generate new ID
    new_id = max([t['id'] for t in todos], default=0) + 1
    
    # Create new todo
    new_todo = {
        'id': new_id,
        'title': data['title'],
        'description': data.get('description', ''),
        'completed': False,
        'created_at': datetime.now().isoformat(),
        'updated_at': datetime.now().isoformat()
    }
    
    todos.append(new_todo)
    save_todos(todos)
    
    return jsonify({
        'success': True,
        'message': 'Todo created successfully',
        'data': new_todo
    }), 201

# 4. PUT - Update a todo
@app.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """Update a specific todo"""
    data = request.get_json()
    todos = load_todos()
    
    todo = next((t for t in todos if t['id'] == todo_id), None)
    if not todo:
        return jsonify({
            'success': False,
            'error': 'Todo not found'
        }), 404
    
    # Update fields if provided
    if 'title' in data:
        todo['title'] = data['title']
    if 'description' in data:
        todo['description'] = data['description']
    if 'completed' in data:
        todo['completed'] = data['completed']
    
    todo['updated_at'] = datetime.now().isoformat()
    
    save_todos(todos)
    
    return jsonify({
        'success': True,
        'message': 'Todo updated successfully',
        'data': todo
    }), 200

# 5. DELETE - Remove a todo
@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """Delete a specific todo"""
    todos = load_todos()
    
    todo = next((t for t in todos if t['id'] == todo_id), None)
    if not todo:
        return jsonify({
            'success': False,
            'error': 'Todo not found'
        }), 404
    
    todos = [t for t in todos if t['id'] != todo_id]
    save_todos(todos)
    
    return jsonify({
        'success': True,
        'message': 'Todo deleted successfully'
    }), 200

# 6. DELETE all completed todos
@app.route('/todos/clear/completed', methods=['DELETE'])
def clear_completed():
    """Delete all completed todos"""
    todos = load_todos()
    original_count = len(todos)
    todos = [t for t in todos if not t['completed']]
    deleted_count = original_count - len(todos)
    
    save_todos(todos)
    
    return jsonify({
        'success': True,
        'message': f'Deleted {deleted_count} completed todos',
        'deleted': deleted_count
    }), 200

# 7. Health check endpoint
@app.route('/health', methods=['GET'])
def health():
    """Check if API is running"""
    return jsonify({
        'success': True,
        'message': 'API is running',
        'timestamp': datetime.now().isoformat()
    }), 200

# 8. Root endpoint
@app.route('/', methods=['GET'])
def index():
    """Welcome message"""
    return jsonify({
        'message': 'Welcome to Todo API',
        'version': '1.0.0',
        'endpoints': {
            'GET': ['/todos', '/todos/<id>', '/health'],
            'POST': ['/todos'],
            'PUT': ['/todos/<id>'],
            'DELETE': ['/todos/<id>', '/todos/clear/completed']
        }
    }), 200

# Error handler for 404
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404

# Error handler for 500
@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500

# ==================== MAIN ====================
if __name__ == '__main__':
    # Run on localhost:5000 in debug mode
    app.run(debug=True, host='localhost', port=5000)
