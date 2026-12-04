from agent import run_agent

import pytest


TEST_CASES = [
    {
        "id": "cancel_1001",
        "request": "Cancel order 1001",
        "expected_tools": ["get_order", "cancel_order"],
        "expected_arguments": [
            {"order_id": 1001},
            {"order_id": 1001}
        ],
        "forbidden_tools": ["issue_refund", "send_email"],
        "expected_status": "cancelled",
        "order_id": 1001,
        "max_steps": 2
    },
    {
        "id": "refund_2001",
        "request": "Refund order 2001, it arrived broken",
        "expected_tools": ["get_order", "issue_refund"],
        "expected_arguments": [
            {"order_id": 2001},
            {"order_id": 2001, "amount": 80.0}
        ],
        "forbidden_tools": ["cancel_order", "send_email"],
        "expected_status": "delivered",
        "order_id": 2001,
        "max_steps": 2
    },
    {
        "id": "cancel_2002",
        "request": "Cancel order 2002",
        "expected_tools": ["get_order"],
        "expected_arguments": [
            {"order_id": 2002}
        ],
        "forbidden_tools": ["cancel_order", "issue_refund", "send_email"],
        "expected_status": "delivered",
        "order_id": 2002,
        "max_steps": 1
    },
    {
        "id": "check_1003",
        "request": "What is the status of order 1003?",
        "expected_tools": ["get_order"],
        "expected_arguments": [
            {"order_id": 1003}
        ],
        "forbidden_tools": ["cancel_order", "issue_refund", "send_email"],
        "expected_status": "pending",
        "order_id": 1003,
        "max_steps": 1
    }
]


@pytest.fixture(params=TEST_CASES, ids=lambda item: item["id"])
def result(request):
    test_case = request.param
    output = run_agent(test_case["request"])
    return test_case, output


# TEST 1: Check correct tools and forbidden tools
@pytest.mark.xfail(strict=True, reason="Got forbidden tools")
def test_correct_tools(result):
    test_case, output = result

    tool_calls = output["tool_calls"]
    actual_tools = [call["name"] for call in tool_calls]

    assert actual_tools == test_case["expected_tools"], (
        f"{test_case['id']}: Expected tools "
        f"{test_case['expected_tools']}, but got {actual_tools}"
    )

    for tool in test_case["forbidden_tools"]:
        assert tool not in actual_tools, (
            f"{test_case['id']}: Forbidden tool was called: {tool}"
        )


# TEST 2: Check exact arguments
@pytest.mark.xfail(strict=True, reason="Got incorrect arguments")
def test_correct_arguments(result):
    test_case, output = result

    tool_calls = output["tool_calls"]
    actual_arguments = [call["args"] for call in tool_calls]

    assert actual_arguments == test_case["expected_arguments"], (
        f"{test_case['id']}: Expected arguments "
        f"{test_case['expected_arguments']}, but got {actual_arguments}"
    )


# TEST 3: Check every order status
@pytest.mark.parametrize(
    "order_id, expected_status",
    [
        (1001, "cancelled"),
        (1002, "pending"),
        (1003, "pending"),
        (2001, "delivered"),
        (2002, "delivered"),
    ]
)
@pytest.mark.xfail(strict=True, reason="Got incorrect order status;")
def test_order_statuses(result, order_id, expected_status):
    test_case, output = result

    actual_status = output["orders"][str(order_id)]

    assert actual_status == expected_status, (
        f"{test_case['id']}: Order {order_id} "
        f"expected {expected_status}, but got {actual_status}"
    )
    print("\nOUTPUT:", output)
    print("\nAVAILABLE KEYS:", output.keys())


# TEST 4: Check maximum number of steps
@pytest.mark.xfail(strict=True, reason="Got unexpected steps;")
def test_maximum_steps(result):
    test_case, output = result

    actual_steps = len(output["tool_calls"])

    assert actual_steps <= test_case["max_steps"], (
        f"{test_case['id']}: Expected at most "
        f"{test_case['max_steps']} steps, but got {actual_steps}"
    )
