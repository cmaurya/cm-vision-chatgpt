def build_context(project, user_text):
    """
    HARD RULE:
    - This function ALWAYS returns a STRING
    - Gemini NEVER receives dicts, images, or screenshots
    """

    parts = []

    parts.append(f"Project: {project}")
    parts.append("")
    parts.append("Conversation rule:")
    parts.append("- You are CM Vision, a contextual AI assistant.")
    parts.append("- You already know the active project.")
    parts.append("- Answer clearly and concisely.")
    parts.append("")
    parts.append(f"User message:\n{user_text}")

    return "\n".join(parts)
