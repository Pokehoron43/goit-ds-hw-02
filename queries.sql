SELECT * FROM tasks
WHERE user_id = 1;

SELECT * FROM tasks
WHERE status_id = (
    SELECT id FROM status
    WHERE name = 'new'
);

UPDATE tasks
SET status_id = (
    SELECT id FROM status WHERE name = 'in progress'
)
WHERE id = 5;

SELECT * FROM users
WHERE id NOT IN (
    SELECT user_id FROM tasks
);

INSERT INTO tasks (title, description, status_id, user_id)
VALUES (
    'New task',
    'Task description',
    1,
    2
);

SELECT * FROM tasks
WHERE status_id != (
    SELECT id FROM status
    WHERE name = 'completed'
);

DELETE FROM tasks
WHERE id = 10;

SELECT * FROM users
WHERE email LIKE '%@gmail.com';

UPDATE users
SET fullname = 'Moroz Yevhen'
WHERE id = 3;

SELECT status.name, COUNT(tasks.id) as task_count
FROM tasks
JOIN status ON tasks.status_id = status.id
GROUP BY status.name;

SELECT tasks.*
FROM tasks
JOIN users ON tasks.user_id = users.id
WHERE users.email LIKE '%@example.com';

SELECT * FROM tasks
WHERE description IS NULL OR description = '';

SELECT users.fullname, tasks.title
FROM tasks
INNER JOIN users ON tasks.user_id = users.id
INNER JOIN status ON tasks.status_id = status.id
WHERE status.name = 'in progress';

SELECT users.fullname, COUNT(tasks.id) as task_count
FROM users
LEFT JOIN tasks ON users.id = tasks.user_id
GROUP BY users.id;
