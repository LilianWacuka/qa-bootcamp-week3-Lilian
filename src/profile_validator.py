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


def isnotified(user):
    settings = user.get("settings", {})
    return settings.get("notifications", False)
print(isnotified(user1))
print(isnotified(user2))
print(isnotified(user3))