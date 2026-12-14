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
    "settings": {}
}

user4 = {
    "id": "412",
    "userName": "Sam",
    "settings": {"notifications": False}
}


def is_notified(user):
    settings = user.get("settings")
    if not isinstance(settings, dict):
        return False
    return settings.get("notifications", False)


if __name__ == "__main__":
    print("Test condition: User has notifications enabled (Mais)")
    print(is_notified(user1))

    print("\nTest condition: User has no settings (Amani)")
    print(is_notified(user2))

    print("\nTest condition: User has empty settings (Paula)")
    print(is_notified(user3))

    print("\nTest condition: User has notifications disabled (Sam)")
    print(is_notified(user4))