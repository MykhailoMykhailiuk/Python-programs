from collections import defaultdict

def getLimitBreaches(timestamps, userIds, actions, m):
    active_sessions = defaultdict(int)
    breached_users = set()

    for user_id, action in zip(userIds, actions):
        if action == "login":
            active_sessions[user_id] += 1

            if active_sessions[user_id] > m:
                breached_users.add(user_id)

        elif action == "logout":
            if active_sessions[user_id] > 0:
                active_sessions[user_id] -= 1

    return sorted(breached_users)


print(getLimitBreaches(
    [1, 2, 3, 4, 5, 6],
    ["user1", "user2", "user1", "user1", "user1", "user2"],
    ["login", "login", "login", "login", "logout", "logout"],
    2
))