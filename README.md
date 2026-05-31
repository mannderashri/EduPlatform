# EduPlatform 🎓

A comprehensive Django-based educational management system for institutions to manage students, professors, authorities, and academic activities.

## 🚀 Features

- **Multi-Role Authentication**: Authority, Professor, and Student dashboards
- **Task Management**: Create and assign tasks/quizzes to students
- **File Management**: Upload and share learning materials
- **Submission System**: Students can submit assignments with file uploads
- **Announcement System**: Broadcast announcements to specific audiences
- **Concern Management**: Students can raise concerns to professors/authorities
- **Department Management**: Organize users by departments
- **Responsive UI**: Modern glass-effect design with role-based interfaces

## 🛠️ Tech Stack

- **Backend**: Django 5.2.7
- **Database**: SQLite (development) / PostgreSQL (production)
- **Frontend**: HTML, CSS, JavaScript
- **File Storage**: Django FileField with media handling
- **Authentication**: Django's built-in auth system

## 📋 Prerequisites

- Python 3.9+ (tested with Python 3.14)
- pip (Python package manager)
- Git

## ⚡ Quick Setup

### 1. Clone Repository
```bash
git clone <repository-url>
cd EduPlatform
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt

# If Pillow fails to install:
pip install Django==5.2.7
pip install --only-binary=all Pillow
```

### 4. Database Setup
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Sample Data (Optional)
```bash
python manage.py setup_sample_data
```

### 6. Run Development Server
```bash
python manage.py runserver
```

Visit: `http://127.0.0.1:8000`

## 👥 Default Credentials

After running `setup_sample_data`:

| Role | Username | Password | Email |
|------|----------|----------|-------|
| Authority | authority1 | authority123 | authority@eduplatform.com |
| Professor | prof1 | professor123 | rajesh.sharma@eduplatform.com |
| Professor | prof2 | professor123 | meera.patel@eduplatform.com |
| Student | student1 | student123 | aman.patel@eduplatform.com |
| Student | student2 | student123 | priya.shah@eduplatform.com |

## 🏗️ Project Structure

```
EduPlatform/
├── accounts/           # User management (Authority, Professor, Student)
├── announcements/      # Announcement system
├── concerns/          # Student concern management
├── core/              # Main app with tasks and authentication
├── materials/         # Learning material uploads
├── submissions/       # Assignment submission system
├── static/           # CSS, JS, images
├── templates/        # HTML templates
├── media/           # User uploaded files
├── EduPlatform/     # Django settings
└── manage.py        # Django management script
```

## 🔧 Configuration

### Environment Variables
Create `.env` file:
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

### Media Files
- Uploaded files stored in `media/` directory
- Materials: `media/materials/`
- Submissions: `media/submissions/`

## 📱 Usage Guide

### For Authorities
- Manage professors and students
- Create department-wide announcements
- Assign tasks to professors/students
- View all submissions and concerns
- Generate reports

### For Professors
- Admit new students
- Upload learning materials
- Create announcements for students
- Assign tasks and quizzes
- Grade student submissions
- Handle student concerns

### For Students
- View announcements and materials
- Submit assignments
- Complete assigned tasks
- Raise concerns to professors/authorities
- Track submission status

## 🚀 Deployment

### Production Setup
1. Set `DEBUG=False` in settings
2. Configure PostgreSQL database
3. Set up static file serving
4. Use gunicorn/uwsgi for WSGI
5. Configure nginx for reverse proxy

### Docker Deployment
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["gunicorn", "EduPlatform.wsgi:application"]
```

## 🔒 Security Features

- CSRF protection enabled
- File upload validation
- User role-based access control
- Secure password hashing
- SQL injection protection

## 🧪 Testing

```bash
# Run tests
python manage.py test

# With coverage
pip install coverage
coverage run manage.py test
coverage report
```

## 📊 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/tasks/` | GET/POST | Task management |
| `/api/materials/` | GET/POST | Learning materials |
| `/api/submissions/` | GET/POST | Assignment submissions |
| `/api/announcements/` | GET/POST | Announcements |

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🐛 Troubleshooting

### Common Issues

**Pillow Installation Error:**
```bash
pip install --only-binary=all Pillow
```

**Database Migration Error:**
```bash
python manage.py makemigrations --empty appname
python manage.py migrate --fake-initial
```

**Static Files Not Loading:**
```bash
python manage.py collectstatic
```

**Permission Denied on Media Files:**
```bash
# Linux/Mac
chmod -R 755 media/
```

## 📞 Support

- Create an issue for bug reports
- Check existing issues before creating new ones
- Provide detailed error messages and steps to reproduce

## 🔄 Version History

- **v1.0.0** - Initial release with core functionality
- Multi-role authentication system
- File upload and management
- Task and submission system

---

**Made with ❤️ for Educational Institutions**