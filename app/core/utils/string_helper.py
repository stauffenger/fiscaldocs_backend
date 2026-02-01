import unicodedata

def normalize_value(s: str) -> str:
    """
    Normalize a string by removing accents and converting to lowercase.
    
    :param s: String to normalize
    :type s: str

    :return: Normalized string without accents and in lowercase
    :rtype: str
    """
    s = unicodedata.normalize("NFKD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))  # drop accents
    s = s.strip().lower()
    return s