# Django Social Network (Template-Based Architecture)

A full-featured, Instagram-inspired social media platform built natively with Django. Unlike SPA-based approaches, this project relies exclusively on Django's robust server-side rendering (Django Templates) to deliver a seamless, multi-page social networking experience.

## 🎯 Purpose
To demonstrate deep proficiency in classical Django Model-View-Template (MVT) architecture, specifically highlighting relational database modeling for social graphs (followers/following), robust user session management, and server-side image processing.

## 📸 Architecture & Workflow

```mermaid
flowchart TD
    subgraph Client [Browser]
        UI_Home["Feed View (home.html)"]
        UI_Profile["Profile View (profile.html)"]
        UI_Explore["Explore View (search.html)"]
    end
    
    subgraph Server [Django MVT Architecture]
        Auth["@login_required Views"]
        Logic["Follow/Like Logic"]
        Template["Django Template Engine"]
    end
    
    subgraph Database [Relational Social Graph]
        User["auth.User (Django Native)"]
        Profile["Profile (1:1 Extension)"]
        Post["Post (UUID Primary Key)"]
        Follower["Followers (M2M Social Graph)"]
        Like["LikePost (Engagement)"]
    end
    
    UI_Home -->|"GET Request"| Auth
    Auth -->|"Check Session"| Logic
    Logic -->|"Query Feed"| Post
    Logic -->|"Context Dict"| Template
    Template -->|"Render HTML"| UI_Home
    User <-->|"OneToOne Relation"| Profile
    User <-->|"Foreign Key"| Follower
    UI_Profile -->|"POST Follow"| Follower
```

## ✨ Features

- **Robust Social Graph**: Features a comprehensive relational structure mapping `Followers` to standard users, enabling dynamic timeline generation based only on accounts the user follows.
- **Server-Side Security**: Utilizes UUIDs (`uuid.uuid4`) as Primary Keys for the `Post` model, preventing enumeration attacks and obscuring exact database volume from end-users.
- **Image Processing Pipeline**: Fully supports multimedia uploads using Django's native `ImageField`, including profile avatars (`roop`) and user-generated post content, utilizing Pillow for backend image routing.
- **Classic MVT Mastery**: Eschews JavaScript frameworks in favor of complex Django Template tagging (`{% for %}`, `{% if %}`) and server-side context passing to generate the entire UI natively.

> [!NOTE]
> *Code Style Note: You may occasionally notice unconventional or non-English variable naming conventions (e.g., `banaw_noya_banda` for user creation, `asli_login_kaaj`) throughout my repositories. This is an intentional stylistic experiment—a personal signature that adds a layer of character to the underlying robust logic.*

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.10+
- Pillow (for image processing)

### Installation
1. **Clone the repository**:
   ```bash
   git clone https://github.com/12345Shahid/social-django.git
   cd social-django
   ```
2. **Install Dependencies**:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install django Pillow
   ```
3. **Run Migrations & Server**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py runserver
   ```

Access the platform at `http://localhost:8000`.

## 📜 License
MIT License
