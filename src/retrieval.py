"""Minimal lexical retrieval pattern for context assembly."""

from dataclasses import dataclass
import re
from typing import Iterable


@dataclass(frozen=True)
class Evidence:
    source: str
    text: str


def _terms(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def _overlap(query_terms: set[str], evidence_terms: set[str]) -> int:
    return sum(
        1
        for query_term in query_terms
        if any(
            evidence_term == query_term
            or (
                len(query_term) >= 5
                and len(evidence_term) >= 5
                and (
                    evidence_term.startswith(query_term[:5])
                    or query_term.startswith(evidence_term[:5])
                )
            )
            for evidence_term in evidence_terms
        )
    )


def retrieve(query: str, evidence_items: Iterable[Evidence], limit: int = 3) -> list[Evidence]:
    if limit <= 0:
        return []

    query_terms = _terms(query)
    ranked: list[tuple[float, Evidence]] = []
    for evidence in evidence_items:
        evidence_terms = _terms(evidence.text)
        overlap = _overlap(query_terms, evidence_terms)
        score = overlap / max(1, len(query_terms))
        if overlap:
            ranked.append((score, evidence))

    ranked.sort(key=lambda item: (-item[0], item[1].source))
    return [item[1] for item in ranked[:limit]]
