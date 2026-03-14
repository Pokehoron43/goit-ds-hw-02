import sqlite3
import random
from faker import Faker

fake = Faker()

def fill_data():

    conn = sqlite3.connect("goit-ds-hw-02.db")
    cursor = conn.cursor()

    users = []
    for _ in range(10):
        fullname = fake.name()
        email = fake.unique.email()
        users.append((fullname, email))

    cursor.executemany(
        "INSERT INTO users (fullname, email) VALUES (?, ?)",
        users
    )

    # отримати id користувачів
    cursor.execute("SELECT id FROM users")
    user_ids = [row[0] for row in cursor.fetchall()]

    # отримати id статусів
    cursor.execute("SELECT id FROM status")
    status_ids = [row[0] for row in cursor.fetchall()]

    tasks = []

    for _ in range(15):
        title = fake.sentence(nb_words=4)
        
        # іноді без опису
        description = fake.text() if random.random() > 0.2 else None
        
        status_id = random.choice(status_ids)
        user_id = random.choice(user_ids)

        tasks.append((title, description, status_id, user_id))

    cursor.executemany(
        "INSERT INTO tasks (title, description, status_id, user_id) VALUES (?, ?, ?, ?)",
        tasks
    )

    conn.commit()
    conn.close()
