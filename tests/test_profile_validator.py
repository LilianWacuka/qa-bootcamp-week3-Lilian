import pytest
from profile_validator import is_notified


@pytest.mark.parametrize(
    "user, expected",
    [
        (
            {"id": "234", "userName": "Mais", "settings": {"notifications": True}},
            True,
        ),
        (
            {"id": "412", "userName": "Sam", "settings": {"notifications": False}},
            False,
        ),
        (
            {"id": "289", "userName": "Amani"},
            False,
        ),
        (
            {"id": "907", "userName": "Paula", "settings": {}},
            False,
        ),
    ],
    ids=[
        "notifications_true",
        "notifications_false",
        "no_settings_key",
        "empty_settings",
    ],
)
def test_is_notified(user, expected):
    assert is_notified(user) is expected