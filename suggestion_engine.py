def get_suggestions(words):
    suggestions = []

    for w in words:
        if w == "fast":
            suggestions.append("Specify response time (e.g., under 2 seconds)")
        elif w == "secure":
            suggestions.append("Specify security (e.g., AES-256 encryption)")
        elif w == "user-friendly":
            suggestions.append("Define usability clearly")
        elif w == "easy":
            suggestions.append("Define number of steps")
        elif w == "reliable":
            suggestions.append("Specify uptime (e.g., 99.9%)")
        elif w == "scalable":
            suggestions.append("Specify number of users supported")
        elif w == "efficient":
            suggestions.append("Define measurable performance")
        elif w == "simple":
            suggestions.append("Define number of steps clearly")

    return suggestions