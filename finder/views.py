import requests
from django.shortcuts import render


def index(request):
    username = request.GET.get("username", "").strip()

    context = {
        "username": username,
        "profile": None,
        "repos": [],
        "error": None,
    }

    if username:
        user_url = f"https://api.github.com/users/{username}"
        repos_url = f"https://api.github.com/users/{username}/repos"

        try:
            user_data = requests.get(user_url, timeout=10).json()
        except requests.RequestException:
            context["error"] = "Could not connect to GitHub. Please check your internet connection."
            return render(request, "finder/index.html", context)

        if "login" not in user_data:
            context["error"] = user_data.get("message", "User not found or API limit reached.")
        else:
            context["profile"] = user_data
            try:
                repos_data = requests.get(repos_url, timeout=10).json()
                if isinstance(repos_data, list):
                    context["repos"] = repos_data
            except requests.RequestException:
                context["error"] = "Profile loaded, but could not fetch repositories."

    return render(request, "finder/index.html", context)
