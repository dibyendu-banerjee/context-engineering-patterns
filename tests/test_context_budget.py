from src.context_budget import allocate_context, estimate_tokens


def test_estimate_tokens_is_bounded_for_empty_text():
    assert estimate_tokens("") == 0


def test_context_budget_reserves_response_tokens():
    allocation = allocate_context(
        context_window=100,
        system_text="System guidance",
        memory_text="Recent state",
        evidence_text="Retrieved evidence",
        reserved_response_tokens=20,
    )
    assert allocation.response_tokens == 20
    assert allocation.remaining_tokens >= 0
    assert sum(
        (
            allocation.system_tokens,
            allocation.memory_tokens,
            allocation.evidence_tokens,
            allocation.response_tokens,
        )
    ) <= 100
