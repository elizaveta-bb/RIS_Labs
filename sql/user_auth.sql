SELECT
    user_id,
    login,
    password,
    user_group
FROM users
WHERE login = %s AND password = %s;