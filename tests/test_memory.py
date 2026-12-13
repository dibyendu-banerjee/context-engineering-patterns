import pytest

from src.memory import SlidingMemory


def test_sliding_memory_keeps_only_recent_turns():
    memory = SlidingMemory(max_turns=2)
    memory.add("user", "one")
    memory.add("assistant", "two")
    memory.add("tool", "three")

    assert [turn.content for turn in memory.snapshot()] == ["two", "three"]


def test_sliding_memory_rejects_empty_content():
    memory = SlidingMemory(max_turns=2)
    with pytest.raises(ValueError):
        memory.add("user", " ")
