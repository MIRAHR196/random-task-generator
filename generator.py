import random

technologies = ["Python", "aiogram", "FastAPI", "PostgreSQL", "NumPy"]
actions = [
    "write a bot",
    "fix a bug",
    "configure dual-boot",
    "optimize the database"
]
excuses = [
    "because the internet went down",
    "because I wanted to drink tea",
    "because inspiration struck",
    "because time is running out"
]

def personal_generator():
    tech = random.choice(technologies)
    action = random.choice(actions)
    excuse = random.choice(excuses)
    print(f"🎯 Random plan: Need to {action} using {tech}, {excuse}! 🚀")

if __name__ == "__main__":
    personal_generator()
