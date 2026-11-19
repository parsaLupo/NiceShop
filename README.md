# 🛍️ NiceShop

### Django-Based E-Commerce Web Application

NiceShop is my first hands-on project built with **Django**. It is an e-commerce web application developed to explore backend development, understand Django's architecture, and gain practical experience building modular web applications with Python.

This project represents an important step in my journey toward becoming a Backend Developer.

## 🚀 Tech Stack

- **Language:** Python
- **Framework:** Django 5.2.1
- **Templating:** Django Templates, Jinja2
- **Image Processing:** Pillow
- **Date & Time:** Jdatetime, Django Jalali Date
- **Version Control:** Git & GitHub

## 📂 Project Structure

The project is organized into separate Django modules to keep different application responsibilities structured and maintainable.

| Module | Responsibility |
|---|---|
| `account_module` | User account functionality |
| `product_module` | Product-related functionality |
| `order_module` | Order management |
| `user_panel_module` | User panel |
| `article_module` | Article and content management |
| `contact_module` | Contact functionality |
| `home_module` | Homepage |
| `site_module` | Shared site functionality |
| `polls` | Polls application |
| `utils` | Shared utilities |
| `eshop_project` | Main Django project configuration |

## ⚙️ Getting Started

Follow these steps to run the project locally.

### 1. Clone the repository

```bash
git clone https://github.com/parsaLupo/NiceShop.git
cd NiceShop
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Run the development server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## 🎯 Learning Objectives

Through building NiceShop, I explored:

- Django project and application structure
- Modular backend development
- Python-based web application development
- Working with Django templates
- Managing dependencies and third-party packages
- Organizing code into reusable application modules

## 📌 Project Status

NiceShop is an educational project and my first practical experience with Django.

It marks the beginning of my journey into backend engineering, and I continue to build on what I learned through more advanced projects.

## 👨‍💻 Author

**Parsa Rafiei**

Computer Engineering Student | Backend Development

- GitHub: [@parsaLupo](https://github.com/parsaLupo)

---

⭐ If you find this project interesting, feel free to explore the repository!
