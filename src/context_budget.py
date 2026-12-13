"""Utilities for estimating and allocating prompt context."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ContextAllocation:
    system_tokens: int
    memory_tokens: int
    evidence_tokens: int
    response_tokens: int
    remaining_tokens: int


def estimate_tokens(text: str) -> int:
    """Use a conservative character-based estimate without model-specific tokenizers."""
    if not text:
        return 0
    return max(1, (len(text) + 3) // 4)


def allocate_context(
    context_window: int,
    system_text: str,
    memory_text: str,
    evidence_text: str,
    reserved_response_tokens: int,
) -> ContextAllocation:
    if context_window <= 0:
        raise ValueError("context_window must be positive")
    if reserved_response_tokens < 0:
        raise ValueError("reserved_response_tokens cannot be negative")

    system_tokens = estimate_tokens(system_text)
    memory_tokens = estimate_tokens(memory_text)
    evidence_tokens = estimate_tokens(evidence_text)

    available = context_window - reserved_response_tokens
    if available < 0:
        raise ValueError("response reserve exceeds context window")

    if system_tokens + memory_tokens + evidence_tokens > available:
        remaining = available - system_tokens
        if remaining < 0:
            raise ValueError("system prompt exceeds available context")
        evidence_tokens = min(evidence_tokens, remaining // 2)
        memory_tokens = min(memory_tokens, remaining - evidence_tokens)

    used = system_tokens + memory_tokens + evidence_tokens + reserved_response_tokens
    return ContextAllocation(
        system_tokens=system_tokens,
        memory_tokens=memory_tokens,
        evidence_tokens=evidence_tokens,
        response_tokens=reserved_response_tokens,
        remaining_tokens=context_window - used,
    )
