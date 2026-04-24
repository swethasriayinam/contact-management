# Contact Management App

A Django-based web application for managing contact information with full CRUD operations, data validation, and persistent storage.

## Features

✅ **CRUD Operations** - Create, Read, Update, and Delete contact records
✅ **Data Validation** - Email uniqueness, phone number format, required fields
✅ **Persistent Storage** - SQLite database for reliable data management
✅ **User-Friendly Interface** - Modern, responsive Bootstrap 5 design
✅ **Contact Details View** - View complete contact information without editing

## Tech Stack

- **Backend**: Django 6.0.4
- **Database**: SQLite
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Validation**: Django Forms with custom validators

## Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Steps

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/ContactManagementApp.git
cd ContactManagementApp
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install django
```

4. **Run migrations**
```bash
python manage.py migrate
```

5. **Start the development server**
```bash
python manage.py runserver
```

6. **Open in browser**
Visit `http://127.0.0.1:8000/`

## Project Structure

```
ContactManagementApp/
├── ContactManagementApp/      # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── contacts/                  # App logic
│   ├── models.py             # Contact model
│   ├── views.py              # CRUD views
│   ├── forms.py              # Form validation
│   ├── urls.py               # URL routing
│   └── templates/            # HTML templates
├── db.sqlite3                # Database
└── manage.py                 # Django CLI
```

## Usage

### Create a Contact
1. Click **➕ Add New Contact** button
2. Fill in the form with contact details
3. Click **💾 Save**

### View Contact Details
1. Click **👁 View** button on any contact
2. See all contact information including address

### Edit a Contact
1. Click **✏ Edit** button on any contact
2. Update the information
3. Click **💾 Save**

### Delete a Contact
1. Click **🗑 Delete** button on any contact
2. Confirm the deletion

## Validation Rules

- **First Name**: Required, cannot be empty
- **Last Name**: Required, cannot be empty
- **Email**: Valid email format, unique (no duplicates)
- **Phone**: Valid phone number format (optional)
- **Address**: Optional field

## License

This project is open source and available under the MIT License.

## Author

Your Name

## Contact & Support

For issues or suggestions, please create an issue on GitHub.
