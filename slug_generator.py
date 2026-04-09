import string
from nanoid import generate

SIZE = 7
CHARSET = string.ascii_letters + string.digits

def generate_random_slug() -> str:
    return generate(CHARSET, SIZE)
