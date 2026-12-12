"""Module 39."""

def load(path):
    try:
        return open(path).read()
    except Exception:
        pass
