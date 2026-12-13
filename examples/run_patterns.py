from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.context_budget import allocate_context
from src.memory import SlidingMemory
from src.prompt import assemble_prompt
from src.retrieval import Evidence, retrieve


def main() -> None:
    memory = SlidingMemory(max_turns=4)
    memory.add("user", "Which authentication controls should the agent gateway enforce?")
    memory.add("assistant", "Use allowlisted tools and least-privilege credentials.")

    evidence = [
        Evidence("security-policy", "The agent gateway must authorize every tool call."),
        Evidence("ops-runbook", "Set timeouts and keep tool output within a size limit."),
        Evidence("weather-policy", "Weather forecasts require a location."),
    ]
    matches = retrieve("tool authorization timeout", evidence)

    evidence_text = "\n".join(
        f"[{item.source}] {item.text}" for item in matches
    )
    prompt = assemble_prompt(
        instruction="Answer from the provided evidence. State uncertainty.",
        user_intent="Summarize the gateway controls.",
        memory=memory.render(),
        evidence=evidence_text,
    )
    budget = allocate_context(
        context_window=4096,
        system_text=prompt.sections["instructions"],
        memory_text=prompt.sections["memory"],
        evidence_text=prompt.sections["evidence"],
        reserved_response_tokens=512,
    )

    print("=== Retrieved evidence ===")
    for item in matches:
        print(f"- {item.source}: {item.text}")
    print("\n=== Context budget ===")
    print(budget)
    print("\n=== Assembled prompt ===")
    print(prompt.text)


if __name__ == "__main__":
    main()
