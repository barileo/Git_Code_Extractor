import os


def get_set_from_env(key: str, default: str = "") -> set[str]:
    value = os.getenv(key, default)

    return {
        item.strip()
        for item in value.split(",")
        if item.strip()
    }


VALID_EXTENSIONS = get_set_from_env(
    "VALID_EXTENSIONS"
)

IGNORE_FOLDERS = get_set_from_env(
    "IGNORE_FOLDERS"
)