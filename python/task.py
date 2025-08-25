import re
from collections import Counter

def top_k_words(text: str, k: int):
    """
    Return top-k most frequent words (case-insensitive).
    Ties: sort alphabetically.
    Non-words ignored.
    """
    # TODO: implement    
    if text:
        words = re.findall(r'\w+', text)
        counts = Counter(words)
        for word, count in counts.items():
            print(f"Word: {word}, Count: {count}")

        return [word for word, count in counts.most_common(k)]
    elif text == "" or k <= 0:
        return []
    else:
        return []
