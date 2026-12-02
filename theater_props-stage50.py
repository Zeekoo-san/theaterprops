# === Stage 50: Подсказки команд ===
# Project: TheaterProps
"""
Suggestion module for TheaterProps: fuzzy command-name matching.

Provides a 'did you mean' hint for misspelled command names using difflib,
with a small configuration for the threshold and a cache to speed up lookups.
"""

import difflib

# How similar a candidate must be (0.0 - 1.0) to be suggested.
SIMILARITY_THRESHOLD = 0.6

# Maximum number of suggestions returned for a single query.
MAX_SUGGESTIONS = 3

# Cache of (command, suggestion_list) pairs to avoid re-computation.
_suggestion_cache = {}


def get_command_suggestions(command: str, valid_commands: list[str]) -> list[str]:
    """Return a list of similar valid command names for a possibly misspelled command.

    Args:
        command: The (possibly misspelled) command name the user typed.
        valid_commands: The list of correct command names to match against.

    Returns:
        A list of valid command names that closely match the input, in order
        of decreasing similarity. Empty if nothing matches the threshold.
    """
    if not command:
        return []

    if command in valid_commands:
        return []

    cache_key = (command, tuple(valid_commands))
    cached = _suggestion_cache.get(cache_key)
    if cached is not None:
        return cached

    suggestions = difflib.get_close_matches(
        command, valid_commands, n=MAX_SUGGESTIONS, cutoff=SIMILARITY_THRESHOLD
    )

    _suggestion_cache[cache_key] = suggestions
    return suggestions


def clear_suggestion_cache() -> None:
    """Clear the internal suggestion cache. Useful between test runs."""
    _suggestion_cache.clear()


def suggest_command(command: str, valid_commands: list[str]) -> str | None:
    """Return the single best suggestion for a misspelled command, or None.

    Args:
        command: The (possibly misspelled) command name the user typed.
        valid_commands: The list of correct command names to match against.

    Returns:
        The most similar valid command name, or None if nothing matches.
    """
    suggestions = get_command_suggestions(command, valid_commands)
    return suggestions[0] if suggestions else None
