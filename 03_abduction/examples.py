"""Abduction: inferring the best explanation."""


def diagnose_http_error(status: int, body: str) -> str:
    """Pick the most plausible cause from the available evidence."""
    if status == 404:
        return "URL is wrong or resource was deleted"
    if status == 401:
        return "Missing or expired authentication"
    if status == 500 and "database" in body.lower():
        return "Database is down or query failed"
    if status == 500:
        return "Server crashed — check logs"
    if status == 429:
        return "Rate-limited — slow down requests"
    return "Unknown — gather more evidence"


def best_explanation(observations: set[str], hypotheses: dict[str, set[str]]) -> str:
    """Choose the hypothesis that explains the most observations."""
    best, best_score = "no good explanation", 0
    for name, predicts in hypotheses.items():
        score = len(observations & predicts)
        if score > best_score:
            best, best_score = name, score
    return best


if __name__ == "__main__":
    print(diagnose_http_error(404, ""))
    print(diagnose_http_error(500, "ERROR: database connection refused"))

    obs = {"wet_grass", "wet_street", "cloudy_sky"}
    hypotheses = {
        "it_rained":   {"wet_grass", "wet_street", "cloudy_sky"},
        "sprinkler":   {"wet_grass"},
        "pipe_burst":  {"wet_street", "wet_grass"},
    }
    print("Best explanation:", best_explanation(obs, hypotheses))
