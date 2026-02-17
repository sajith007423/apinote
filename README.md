# Notes Management API

A simple CRUD REST API using Django and Django REST Framework for managing personal notes.

## Features

- **Authentication**: User registration and login (Token-based).
- **CRUD Operations**: Create, Read, Update, Delete notes.
- **Permissions**: Users can only access their own notes.
- **Filtering**: Filter notes by `archived` status.
- **Search**: Search notes by title or content.
- **Documentation**: Swagger/OpenAPI documentation.

## Requirements

- Python 3.8+
- Django
- Django REST Framework
- drf-spectacular

## Setup & Installation

1. **Clone the repository**:

    ```bash
    git clone <repository-url>
    cd notes_project
    ```

2. **Install dependencies**:

    ```bash
    pip install django djangorestframework drf-spectacular
    ```

3. **Apply migrations**:

    ```bash
    python manage.py migrate
    ```

4. **Run the server**:

    ```bash
    python manage.py runserver
    ```

## API Documentation

Once the server is running, you can access the API documentation at:

- Swagger UI: `http://localhost:8000/api/schema/swagger-ui/`
- ReDoc: `http://localhost:8000/api/schema/redoc/`

## Example API Requests

### 1. Register a User

**POST** `/api/register/`

```json
{
    "username": "testuser",
    "password": "testpassword"
}
```

### 2. Login

**POST** `/api/login/`

```json
{
    "username": "testuser",
    "password": "testpassword"
}
```

*Response returns a `token`.*

### 3. Create a Note

**POST** `/api/notes/`
**Headers**: `Authorization: Token <your_token>`

```json
{
    "title": "My First Note",
    "content": "This is the content of my note."
}
```

### 4. List Notes

**GET** `/api/notes/`
**Headers**: `Authorization: Token <your_token>`

### 5. Filter Archived Notes

**GET** `/api/notes/?archived=true`

### 6. Search Notes

**GET** `/api/notes/?search=First`
