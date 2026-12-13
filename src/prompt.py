"""Provider-neutral prompt assembly with explicit context boundaries."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Prompt:
    text: str
    sections: dict[str, str]


def assemble_prompt(
    instruction: str,
    user_intent: str,
    memory: str = "",
    evidence: str = "",
) -> Prompt:
    sections = {
        "instructions": instruction.strip(),
        "memory": memory.strip(),
        "evidence": evidence.strip(),
        "user_intent": user_intent.strip(),
    }
    text = "\n\n".join(
        f"<{name}>\n{value}\n</{name}>"
        for name, value in sections.items()
        if value
    )
    return Prompt(text=text, sections=sections)
