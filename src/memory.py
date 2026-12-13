"""Small bounded memory implementations for agent context."""

from collections import deque
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class MemoryTurn:
    role: str
    content: str


class SlidingMemory:
    def __init__(self, max_turns: int) -> None:
        if max_turns <= 0:
            raise ValueError("max_turns must be positive")
        self._turns = deque(maxlen=max_turns)

    def add(self, role: str, content: str) -> None:
        if role not in {"user", "assistant", "tool"}:
            raise ValueError("role must be user, assistant, or tool")
        if not content.strip():
            raise ValueError("content cannot be empty")
        self._turns.append(MemoryTurn(role=role, content=content.strip()))

    def extend(self, turns: Iterable[MemoryTurn]) -> None:
        for turn in turns:
            self.add(turn.role, turn.content)

    def render(self) -> str:
        return "\n".join(
            f"{turn.role}: {turn.content}" for turn in self._turns
        )

    def snapshot(self) -> tuple[MemoryTurn, ...]:
        return tuple(self._turns)
