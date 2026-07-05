# TeamBoard API

A Django REST Framework backend for TeamBoard, a B2B knowledge base platform where companies can register, authenticate, search a knowledge base, and track API usage.

---

## Features

- Company Registration

- JWT Authentication

- Automatic Company Profile Creation using Django Signals

- Knowledge Base Search

- Query Logging

- Admin Usage Summary

- Django Admin Panel

- PostgreSQL Support

- Docker Support

---

## Tech Stack

- Python 3.x

- Django

- Django REST Framework

- Simple JWT

- PostgreSQL

- Docker

---

## Project Structure

```

teamboard/

│

├── api/

│   ├── [models.py](http://models.py)

│   ├── [views.py](http://views.py)

│   ├── [serializers.py](http://serializers.py)

│   ├── [signals.py](http://signals.py)

│   ├── [permissions.py](http://permissions.py)

│   ├── [urls.py](http://urls.py)

│   └── [admin.py](http://admin.py)

│

├── teamboard/

│   ├── [settings.py](http://settings.py)

│   ├── [urls.py](http://urls.py)

│   └── [wsgi.py](http://wsgi.py)

│

├── [manage.py](http://manage.py)

├── requirements.txt

├── docker-compose.yml

└── [README.md](http://README.md)

```

---

## Installation

Clone the repository

```bash

git clone <repository-url>

cd teamboard

```

Create virtual environment

```bash

python -m venv venv

```

Activate virtual environment

Windows

```bash

venv\Scripts\activate

```

Install dependencies

```bash

pip install -r requirements.txt

```

Run migrations

```bash

python [manage.py](http://manage.py) migrate

```

Create superuser

```bash

python [manage.py](http://manage.py) createsuperuser

```

Start server

```bash

python [manage.py](http://manage.py) runserver

```

---

## Docker

Start PostgreSQL

```bash

docker compose up -d

```

---

## API Endpoints

### Register

```

POST /api/auth/register/

```

Registers a new company.

---

### Login

```

POST /api/auth/login/

```

Returns JWT Access Token.

---

### Knowledge Base Search

```

POST /api/kb/query/

```

Requires Bearer Token.

Searches knowledge base and creates a QueryLog entry.

---

### Usage Summary

```

GET /api/admin/usage-summary/

```

Accessible only to Admin companies.

Returns usage statistics.

---

## Authentication

This project uses JWT Authentication.

Include the access token in every protected request.

```

Authorization: Bearer <access_token>

```

---

## Admin Panel

```

[http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

```

Available models

- Company

- KBEntry

- QueryLog

---

## Tested Scenarios

The following scenarios were tested using Postman.

1. Register Success

2. Register Duplicate User

3. Login Success

4. Invalid Login

5. KB Query Without Token

6. KB Query Empty Search

7. KB Query With Results

8. KB Query Without Results

9. Usage Summary With Client Role

10. Usage Summary With Admin Role

11. QueryLog Verification

---

## Author

Akhila