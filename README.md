# 📋 TaskMaster API

**TaskMaster** is a powerful Backend API designed to power Kanban-style project management applications (similar to Trello). Built using **Django REST Framework (DRF)**, it moves beyond standard HTML templates to serve raw JSON data, making it suitable for React, Vue, or mobile app frontends.

This project demonstrates advanced Django concepts including **Serializers**, **ViewSets**, **Routers**, and **Nested Data Relationships**.

## 🌟 Key Features

* **RESTful Architecture:** Fully compliant REST API serving JSON data.
* **Hierarchical Data:** Implements a 3-layer data structure: **Boards** ➡️ **Lists** ➡️ **Cards**.
* **Nested Serialization:** Fetches a Board and all its Lists/Cards in a single API request for efficiency.
* **Advanced Security:**
    * **Row-Level Permissions:** Users can *only* view and edit boards they created.
    * **Automatic Ownership:** New boards are automatically assigned to the logged-in user.
* **Efficient Codebase:** Utilizes DRF **ViewSets** and **Routers** to handle complex CRUD logic with minimal code.
* **Browsable API:** Includes a developer-friendly web interface for testing endpoints directly in the browser.

## 🛠️ Tech Stack

* **Framework:** Django 5.x
* **API Toolkit:** Django REST Framework (DRF)
* **Language:** Python 3.x
* **Database:** SQLite (Dev)
* **Tools:** Postman (for API testing)

## 🔌 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| **GET / POST** | `/api/boards/` | List all boards or Create a new one |
| **GET / PUT / DEL** | `/api/boards/<id>/` | Retrieve, Update, or Delete a board |
| **POST** | `/api/lists/` | Create a new List (requires Board ID) |
| **POST** | `/api/cards/` | Create a new Card (requires List ID) |

*(Note: All endpoints require Authentication)*

## ⚙️ Installation & Setup

**1. Clone the repository**
```bash
git clone https://github.com/vishnupramod2003/Task-Master-API.git
cd Task-Master-API
