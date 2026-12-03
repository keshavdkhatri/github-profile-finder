# GitHub Profile Finder

A clean web application and command-line tool built with **Python**, **Django**, and the **GitHub REST API** to search any GitHub username and view their profile details, follower statistics, and public repositories.

## Features

- **Web Interface (Django):** Search any GitHub username through a responsive UI built with Django templates and custom CSS.
- **Profile Overview:** Displays user avatar, display name, handle, bio, location, company, follower/following counts, and public repository count.
- **Repository Cards:** Lists public repositories with language tags, descriptions, star counts, fork counts, and direct GitHub links.
- **Error Handling:** Gracefully handles invalid/non-existent usernames and API rate limits.
- **CLI Version (`user.py`):** Includes the standalone Python terminal script created as the initial prototype before building the Django web app.

## Tech Stack

- **Backend:** Python, Django, `requests`
- **Frontend:** HTML5, CSS3 (Django Templates)
- **API:** GitHub REST API (`/users/{username}` and `/users/{username}/repos`)

## Project Structure

```text
github-profile-finder/
├── config/             # Django project settings and root URL configuration
├── finder/             # Main Django app (views, URLs, templates, static CSS)
├── manage.py           # Django CLI utility
├── user.py             # Standalone terminal version of the profile finder
├── requirements.txt    # Python dependencies
└── .gitignore          # Ignored local/environment files
```

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/keshavdkhatri/github-profile-finder.git](https://github.com/keshavdkhatri/github-profile-finder.git)
   cd github-profile-finder
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   ```
   * **Windows (PowerShell):** `venv\Scripts\Activate.ps1`
   * **macOS / Linux:** `source venv/bin/activate`

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

5. Open `http://127.0.0.1:8000/` in your browser and search any GitHub username.