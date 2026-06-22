# 📝 Todo API

A simple and clean RESTful API built with Python Flask for managing todos. Perfect for learning API development with CRUD operations.

## Features

- ✅ Create, Read, Update, Delete todos (CRUD)
- ✅ Simple JSON file storage (no database needed)
- ✅ CORS enabled for frontend integration
- ✅ Error handling and validation
- ✅ Timestamps for creation and updates
- ✅ Clean, beginner-friendly code

## Tech Stack

- **Python 3.8+**
- **Flask** - Web framework
- **Flask-CORS** - Handle cross-origin requests
- **JSON** - Data storage

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/todo-api.git
cd todo-api
```

### 2. Create a virtual environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the application
```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Base URL
```
http://localhost:5000
```

### 1. Get All Todos
```
GET /todos
```

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "title": "Learn Flask",
      "description": "Build API with Flask",
      "completed": false,
      "created_at": "2024-01-15T10:30:00.000000",
      "updated_at": "2024-01-15T10:30:00.000000"
    }
  ],
  "count": 1
}
```

### 2. Get Single Todo
```
GET /todos/<id>
```

**Example:**
```
GET /todos/1
```

**Response:**
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "Learn Flask",
    "description": "Build API with Flask",
    "completed": false,
    "created_at": "2024-01-15T10:30:00.000000",
    "updated_at": "2024-01-15T10:30:00.000000"
  }
}
```

### 3. Create Todo
```
POST /todos
```

**Request Body:**
```json
{
  "title": "Learn Flask",
  "description": "Build API with Flask"
}
```

**Response (201 Created):**
```json
{
  "success": true,
  "message": "Todo created successfully",
  "data": {
    "id": 1,
    "title": "Learn Flask",
    "description": "Build API with Flask",
    "completed": false,
    "created_at": "2024-01-15T10:30:00.000000",
    "updated_at": "2024-01-15T10:30:00.000000"
  }
}
```

### 4. Update Todo
```
PUT /todos/<id>
```

**Example:**
```
PUT /todos/1
```

**Request Body:**
```json
{
  "title": "Learn Flask Deeply",
  "completed": true
}
```

**Response:**
```json
{
  "success": true,
  "message": "Todo updated successfully",
  "data": {
    "id": 1,
    "title": "Learn Flask Deeply",
    "description": "Build API with Flask",
    "completed": true,
    "created_at": "2024-01-15T10:30:00.000000",
    "updated_at": "2024-01-15T10:35:00.000000"
  }
}
```

### 5. Delete Todo
```
DELETE /todos/<id>
```

**Example:**
```
DELETE /todos/1
```

**Response:**
```json
{
  "success": true,
  "message": "Todo deleted successfully"
}
```

### 6. Clear Completed Todos
```
DELETE /todos/clear/completed
```

**Response:**
```json
{
  "success": true,
  "message": "Deleted 2 completed todos",
  "deleted": 2
}
```

### 7. Health Check
```
GET /health
```

**Response:**
```json
{
  "success": true,
  "message": "API is running",
  "timestamp": "2024-01-15T10:30:00.000000"
}
```

## Testing with cURL

### Create a todo
```bash
curl -X POST http://localhost:5000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn API", "description": "Build REST API"}'
```

### Get all todos
```bash
curl http://localhost:5000/todos
```

### Update a todo
```bash
curl -X PUT http://localhost:5000/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

### Delete a todo
```bash
curl -X DELETE http://localhost:5000/todos/1
```

## Testing with Postman

1. Download and install [Postman](https://www.postman.com/downloads/)
2. Import the API endpoints above
3. Test each endpoint with the provided examples

## File Structure

```
todo-api/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── todos.json         # Data storage (auto-created)
├── README.md          # This file
├── .gitignore         # Git ignore file
└── .env              # Environment variables (optional)
```

## How It Works

- **Data Storage**: Uses `todos.json` file to store data (automatically created on first run)
- **ID Management**: Auto-increments ID for each new todo
- **Timestamps**: Records when todos are created and updated
- **Error Handling**: Returns meaningful error messages with proper HTTP status codes

## Common HTTP Status Codes

- `200 OK` - Request succeeded
- `201 Created` - New resource created successfully
- `400 Bad Request` - Invalid request data
- `404 Not Found` - Resource doesn't exist
- `500 Internal Server Error` - Server error

## Future Enhancements

- Add database (SQLite, PostgreSQL)
- Add user authentication
- Add todo categories/tags
- Add todo priorities
- Add due dates with reminders
- Add search and filtering
- Add unit tests

## Learning Resources

- [Flask Official Docs](https://flask.palletsprojects.com/)
- [REST API Best Practices](https://restfulapi.net/)
- [HTTP Status Codes](https://httpwg.org/specs/rfc7231.html#status.codes)

## License

This project is open source and available under the MIT License.

## Author

Created as a learning project for API development with Flask.

---

**Happy coding! 🚀**
