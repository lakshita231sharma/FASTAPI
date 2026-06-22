# Quick Start Guide

## 1. Setup (First Time Only)

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## 2. Run the API

```bash
python app.py
```

You should see:
```
 * Running on http://localhost:5000
 * Debug mode: on
```

## 3. Test the API

Open another terminal and try these commands:

### Create your first todo
```bash
curl -X POST http://localhost:5000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "description": "Milk, eggs, bread"}'
```

### Get all todos
```bash
curl http://localhost:5000/todos
```

### Update a todo (mark as complete)
```bash
curl -X PUT http://localhost:5000/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

### Delete a todo
```bash
curl -X DELETE http://localhost:5000/todos/1
```

## 4. What You're Learning

By building this API, you're learning:

✅ **REST API Concepts**
- GET (retrieve data)
- POST (create data)
- PUT (update data)
- DELETE (remove data)

✅ **Flask Basics**
- Routes (@app.route)
- Request/Response handling
- JSON responses
- Error handling

✅ **Data Management**
- Reading/writing JSON files
- ID generation
- Timestamps

✅ **Software Development**
- Project structure
- Comments and documentation
- Version control (Git)

## 5. Next Steps

1. **Test thoroughly** - Try all endpoints with different inputs
2. **Break it intentionally** - What happens if you send bad data?
3. **Modify and expand** - Add new features like:
   - Categories for todos
   - Priority levels
   - Due dates
   - Tags

4. **Push to GitHub**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Todo API"
   git branch -M main
   git remote add origin https://github.com/yourusername/todo-api.git
   git push -u origin main
   ```

## 6. Common Issues

**Port 5000 already in use?**
```bash
python app.py --port 5001
```

**Module not found error?**
```bash
# Make sure venv is activated, then:
pip install -r requirements.txt
```

**JSON file errors?**
- Delete `todos.json` and restart - it will be recreated

## 7. Using with a Frontend

You can build a simple HTML/JS frontend that calls this API:

```html
<!-- Simple example -->
<button onclick="getTodos()">Get Todos</button>

<script>
async function getTodos() {
  const response = await fetch('http://localhost:5000/todos');
  const data = await response.json();
  console.log(data);
}
</script>
```

---

Good luck! 🎉
