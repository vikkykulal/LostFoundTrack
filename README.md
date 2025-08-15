# 🎓 Python Assessment - Lost & Found Portal

A comprehensive Campus Lost & Found Portal system built with Python, featuring two different architectural approaches.

## 📁 Project Structure

### 🏗️ **Project Folder** - Layered Architecture (3-Tier)
- **`item_model.py`** - Data model layer
- **`LostFoundDbDao.py`** - Data Access Object layer
- **`LostFoundService.py`** - Business logic layer
- **`LostFoundCLI.py`** - User interface layer
- **`sample_data.py`** - Sample data generator
- **`ARCHITECTURE.md`** - Architecture documentation

### 🔧 **Project1 Folder** - Monolithic Architecture
- **`lostfound.py`** - Single-file implementation
- **`projectarchit.md`** - Visual architecture documentation

### 📚 **Daily Challenges** (day1-day14)
Various Python programming challenges and solutions covering:
- Data structures and algorithms
- String manipulation
- Dynamic programming
- Database operations
- API development

## 🚀 Features

### ✨ **Lost & Found Portal Features:**
- 📝 Report lost/found items with automatic timestamping
- 🎯 Smart auto-matching between found and lost items
- 🔍 Advanced search and filtering capabilities
- 📊 Category-based organization
- 🔄 Status tracking (Lost/Found/Returned/Matched)
- 🗄️ SQLite database for data persistence
- 💡 Intelligent matching suggestions

### 🏛️ **Architecture Patterns:**
- **Layered Architecture** (project/) - Separation of concerns, maintainable
- **Monolithic Architecture** (project1/) - Simple, single-file approach

## 🛠️ Technologies Used

- **Python 3.x** - Core programming language
- **SQLite3** - Database storage
- **Enum** - Status management
- **DateTime** - Timestamp handling
- **Object-Oriented Programming** - Class-based design

## 🚀 Quick Start

### Running the Layered Architecture Version:
```bash
cd project
python LostFoundCLI.py
```

### Running the Monolithic Version:
```bash
cd project1
python lostfound.py
```

## 📊 Database Schema

```sql
CREATE TABLE items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    description TEXT NOT NULL,
    category TEXT NOT NULL,
    status TEXT NOT NULL,
    date_reported DATETIME NOT NULL
);
```

## 🎯 How Auto-Matching Works

1. **Report Found Item** - User reports an item as "Found"
2. **Automatic Search** - System searches all "Lost" items
3. **Smart Matching** - Matches by description keywords and category
4. **Display Results** - Shows potential matches with details
5. **Contact Suggestion** - Prompts user to contact item owners

## 🤝 Contributing

This project demonstrates various Python programming concepts and architectural patterns. Feel free to explore the different implementations and daily challenge solutions.

## 📄 License

Educational project for Python assessment purposes.

---

*Built with ❤️ for learning Python development and software architecture patterns*
