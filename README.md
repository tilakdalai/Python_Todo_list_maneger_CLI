# 🧠 Advanced CLI To-Do List Manager

A feature-rich, industry-level Command Line Interface (CLI) To-Do List Manager built in Python. This project demonstrates clean architecture, file persistence, modular design, and practical productivity features.

---

## 🚀 Features

### ✅ Core Functionalities

- Add, view, delete, and mark tasks as completed
- Persistent storage using JSON (data survives restarts)
- Menu-driven CLI interface

### 🔥 Advanced Features

- Priority levels (Low / Medium / High)
- Due date tracking with overdue detection ⚠️
- Tags support for categorization
- Search functionality (by keyword)
- Task statistics (completion rate, pending tasks)
- Automatic file handling and error recovery

### 🛡️ Robust Design

- Handles corrupted JSON files gracefully
- Auto-creates storage file if missing
- Clean and readable code with type hints

---

## 🧱 Project Structure

```
todo-manager/
│── todo_list.py          # Main CLI application
│── tasks.json            # Data storage file (auto-created)
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/tilakdalai/Python_Todo_list_maneger_CLI.git
cd Python_Todo_list_maneger_CLI
```

### 2. Run the Application

```bash
python main.py
```

---

## 🖥️ Usage

```
====== TO-DO MANAGER ======
1. Add Task
2. View Tasks
3. Mark Task Done
4. Delete Task
5. Search Tasks
6. Stats
7. Exit
```

Follow on-screen prompts to manage your tasks efficiently.

---

## 📊 Example Task Structure (JSON)

```json
{
  "id": 1,
  "title": "Complete assignment",
  "priority": "high",
  "due_date": "2026-05-01",
  "tags": ["college", "urgent"],
  "done": false,
  "created_at": "2026-04-27 10:30:00"
}
```

---

## 💡 Future Enhancements

- 🎨 Colored CLI UI (using colorama)
- 📅 Daily reminders for due tasks
- 🧠 Productivity analytics (streaks, trends)
- 🔐 Multi-user support
- ⏱️ Pomodoro timer integration
- 🌐 Convert to Web App (React + Flask)

---

## 🧑‍💻 Author

**Tilak Dalai**  
B.Tech CSE Student
