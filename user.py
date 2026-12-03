import requests

username = input("Enter GitHub username: ").strip()

user_url = f"https://api.github.com/users/{username}"
repos_url = f"https://api.github.com/users/{username}/repos"

user = requests.get(user_url, timeout=10).json()

# GitHub returns a 'message' key when a user is not found or rate-limited
if "login" not in user:
    print("User not found or API limit reached.")
else:
    print("\n--- Profile Details ---")
    print("Name:", user.get("name"))
    print("Username:", user.get("login"))
    print("Bio:", user.get("bio"))
    print("Profile Picture:", user.get("avatar_url"))
    print("Public Repos:", user.get("public_repos"))
    print("Followers:", user.get("followers"))
    print("Following:", user.get("following"))

    repos = requests.get(repos_url, timeout=10).json()
    print("\n--- Public Repositories ---")
    for repo in repos:
        print(f"- {repo.get('name')} ({repo.get('language')}) | Stars: {repo.get('stargazers_count')}")
        print("  URL:", repo.get("html_url"))


