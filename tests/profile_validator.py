# Create a user profile validator

user1 = {
    "id": "234",
    "userName": "Mais",
    "settings": {
        "notifications": True
    }
}

user2 = {
    "id": "289",
    "userName": "Amani"
}

user3 = {
    "id": "907",
    "userName": "Paula",
    "settings": {
        "notifications": False
    }
}


def is_notified(user):
    settings = user.get("settings", {})
    return settings.get("notifications", False)


print(is_notified(user1))
print(is_notified(user2))
print(is_notified(user3))