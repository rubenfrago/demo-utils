def clamp(value, min_val, max_val):
    """Constrain value to [min_val, max_val]."""
    return max(min_val, min(value, max_val))


def chunk(lst, size):
    """Split lst into sublists of length size."""
    return [lst[i:i + size] for i in range(0, len(lst), size)]


def slugify(text):
    """Convert text to a URL-friendly slug."""
    import re
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_]+', '-', text)
    return text.strip('-')
