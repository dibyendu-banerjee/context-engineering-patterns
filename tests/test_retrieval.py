from src.retrieval import Evidence, retrieve


def test_retrieval_ranks_matching_evidence():
    evidence = [
        Evidence("weather", "Weather forecast for a city"),
        Evidence("tools", "Allowlist and authorize every tool call"),
        Evidence("operations", "Set tool timeouts and limits"),
    ]
    matches = retrieve("tool authorization", evidence)

    assert matches
    assert matches[0].source == "tools"
