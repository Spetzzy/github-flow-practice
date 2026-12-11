commands = {
    "git status": "See what has changed",
    "git add .": "Stage all changes",
    "git commit -m": "Save staged changes with a message",
    "git push": "Upload commits to GitHub",
}

for cmd, description in commands.items():
    print(f"{cmd:<18} {description}")
