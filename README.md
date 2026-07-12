Library Management App

## Overview

Library Management is a custom Frappe application developed using the Frappe Framework. It allows employees to request books, while administrators manage book requests and issue books.

---

## Features

### 1. Book DocType
- Book Name
- Author
- Category
- ISBN
- Status
- Total Copies

### 2. Book Request DocType
- Employee
- Book
- Request Date
- Status

### 3. Client Script
- Automatically sets Request Date to today's date.
- Prevents saving if Request Date is earlier than today.
- Displays a success message after saving.

### 4. Server-side Logic
- Updates Book Status to **Issued** when a Book Request is approved.
- Prevents approval if the selected book is already issued.

### 5. Script Report
**Book Request Report**

Displays:
- Employee
- Book
- Request Date
- Status

Filters:
- Employee
- Status
- Date Range

### 6. REST API
Returns all available books.

---

# Installation

## Step 1: Go to your Frappe Bench

```bash
cd ~/frappe-bench
```

## Step 2: Get the App

```bash
bench get-app library_management
```

> If the app already exists, skip this step.

## Step 3: Install the App

```bash
bench --site mysite.local install-app library_management
```

## Step 4: Run Database Migration

```bash
bench --site mysite.local migrate
```

## Step 5: Start Frappe

```bash
bench start
```

Open your browser:

```
http://127.0.0.1:8000
```

Login as **Administrator**.

---

# REST API

## Endpoint

```
GET /api/method/library_management.api.get_available_books
```

### Description

Returns all books whose **Status** is **Available**.

### Success Response

```json
{
    "message": "Success",
    "books": [
        {
            "name": "Python Programming",
            "author": "Alok"
        }
    ]
}
```

### No Books Available

```json
{
    "message": "No books available",
    "books": []
}
```

---

# Technologies Used

- Python
- JavaScript
- Frappe Framework
- ERPNext
- MariaDB

---

# Project Structure

```
library_management/
│
├── api.py
├── hooks.py
├── modules.txt
├── config/
├── public/
├── templates/
└── library_management/
    ├── doctype/
    │   ├── book/
    │   └── book_request/
    └── report/
        └── book_request_report/
```

---

# Author

**Aalok Shah**

B.Tech (Data Science & AI)

IPS Academy, Indore
