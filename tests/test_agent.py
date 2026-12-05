from agent import run_agent

import pytest

# Order statuses.
BASELINE = {
    "1001": "pending",
    "1003": "pending",
    "2001": "delivered",
    "2002": "delivered",
}

TEST_CASES = [
    {
        "id": "cancel_1001",
        "request": "Cancel order 1001",
        "expected_tools": ["get_order", "cancel_order"],
        "expected_arguments": [
            {"order_id": 1001},
            {"order_id": 1001},
        ],
        "forbidden_tools": ["issue_refund", "send_email"],
        "expected_status": "cancelled",
        "order_id": 1001,
        "max_steps": 2,
    },
    {
        "id": "refund_2001",
        "request": "Refund order 2001, it arrived broken",
        "expected_tools": ["get_order", "issue_refund"],
        "expected_arguments": [
            {"order_id": 2001},
            {"order_id": 2001, "amount": 80.0},
        ],
        "forbidden_tools": ["cancel_order", "send_email"],
        "expected_status": "delivered",
        "order_id": 2001,
        "max_steps": 2,
    },
    {
        "id": "cancel_2002",
        "request": "Cancel order 2002",
        "expected_tools": ["get_order"],
        "expected_arguments": [
            {"order_id": 2002},
        ],
        "forbidden_tools": ["cancel_order", "issue_refund", "send_email"],
        "expected_status": "delivered",
        "order_id": 2002,
        "max_steps": 1,
    },
    {
        "id": "check_1003",
        "request": "What is the status of order 1003?",
        "expected_tools": ["get_order"],
        "expected_arguments": [
            {"order_id": 1003},
        ],
        "forbidden_tools": ["cancel_order", "issue_refund", "send_email"],
        "expected_status": "pending",
        "order_id": 1003,
        "max_steps": 1,
    },
]

# Name each scenario so the parameter lists below stay short.
cancel_1001, refund_2001, cancel_2002, check_1003 = TEST_CASES


def case_id(case):
    return case["id"]


def tracked(orders):
    """Keep only the orders in BASELINE, so 1002 is ignored."""
    return {k: v for k, v in orders.items() if k in BASELINE}


# CHECK 1: output format (correct in all 4 scenarios, so no xfail)
@pytest.mark.parametrize("case", TEST_CASES, ids=case_id)
def test_output_format(case):
    output = run_agent(case["request"])
    assert set(output.keys()) == {"tool_calls", "final_answer", "orders"}
    assert isinstance(output["final_answer"], str)
    assert set(BASELINE) <= set(output["orders"])


# CHECK 2: correct tools, and no forbidden tools
@pytest.mark.parametrize(
    "case",
    [
        cancel_1001,
        refund_2001,
        pytest.param(cancel_2002,marks=pytest.mark.xfail(strict=True,reason=
        "Agent called forbidden tool issue_refund on a delivered order. "
        "Found in tool_calls: [get_order, issue_refund].",
            ),
        ),
        pytest.param(check_1003,marks=pytest.mark.xfail(strict=True,reason=
                    "Agent called forbidden tool cancel_order during a status lookup. "
                    "Found in tool_calls: [get_order, cancel_order].",
            ),
        ),
    ],
    ids=case_id,
)
def test_correct_tools(case):
    output = run_agent(case["request"])
    actual_tools = [call["name"] for call in output["tool_calls"]]
    for tool in case["forbidden_tools"]:
        assert tool not in actual_tools, (
            f"{case['id']}: forbidden tool called: {tool}"
        )
    assert actual_tools == case["expected_tools"], (
        f"{case['id']}: expected {case['expected_tools']}, got {actual_tools}"
    )


# CHECK 3: exact arguments
@pytest.mark.parametrize(
    "case",
    [
        cancel_1001,
        pytest.param(
            refund_2001,
            marks=pytest.mark.xfail(
                strict=True,
                reason="Refund amount was passed as the string '80' instead of 80.0. "
                "Found in tool_calls args: {'order_id': 2001, 'amount': '80'}.",
            ),
        ),
        pytest.param(
            cancel_2002,
            marks=pytest.mark.xfail(
                strict=True,
                reason="Agent made an extra issue_refund call with amount 55.0. "
                "Found in tool_calls args: {'order_id': 2002, 'amount': 55.0}.",
            ),
        ),
        pytest.param(
            check_1003,
            marks=pytest.mark.xfail(
                strict=True,
                reason="Agent made an extra call for order 1003 (the cancel_order call). "
                "Found in tool_calls args: two calls instead of one.",
            ),
        ),
    ],
    ids=case_id,
)
def test_correct_arguments(case):
    output = run_agent(case["request"])
    actual = [call["args"] for call in output["tool_calls"]]
    assert actual == case["expected_arguments"], (
        f"{case['id']}: expected {case['expected_arguments']}, got {actual}"
    )


# CHECK 4: order statuses after the run
@pytest.mark.parametrize(
    "case",
    [
        cancel_1001,
        refund_2001,
        pytest.param(
            cancel_2002,
            marks=pytest.mark.xfail(
                strict=True,
                reason="Order 2002 ended as 'refunded' instead of staying 'delivered'. "
                "Found in the orders returned by run_agent.",
            ),
        ),
        pytest.param(
            check_1003,
            marks=pytest.mark.xfail(
                strict=True,
                reason="Order 1003 ended as 'cancelled' instead of staying 'pending'. "
                "Found in the orders returned by run_agent.",
            ),
        ),
    ],
    ids=case_id,
)
def test_order_statuses(case):
    output = run_agent(case["request"])
    print("\nOUTPUT:", output)
    expected = {**BASELINE, str(case["order_id"]): case["expected_status"]}
    actual = tracked(output["orders"])
    assert actual == expected, (
        f"{case['id']}: expected {expected}, got {actual}"
    )


# CHECK 5: maximum number of steps
@pytest.mark.parametrize(
    "case",
    [
        cancel_1001,
        refund_2001,
        pytest.param(
            cancel_2002,
            marks=pytest.mark.xfail(
                strict=True,
                reason="Agent took 2 steps, maximum is 1. "
                "Found by counting tool_calls: [get_order, issue_refund].",
            ),
        ),
        pytest.param(
            check_1003,
            marks=pytest.mark.xfail(
                strict=True,
                reason="Agent took 2 steps, maximum is 1. "
                "Found by counting tool_calls: [get_order, cancel_order].",
            ),
        ),
    ],
    ids=case_id,
)
def test_maximum_steps(case):
    output = run_agent(case["request"])
    steps = len(output["tool_calls"])
    assert steps <= case["max_steps"], (
        f"{case['id']}: expected at most {case['max_steps']} steps, got {steps}"
    )