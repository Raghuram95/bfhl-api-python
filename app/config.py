import os

# Default values (change or set environment variables)
FULL_NAME = os.getenv("FULL_NAME", "john_doe").strip().lower().replace(" ", "_")
DOB_DDMMYYYY = os.getenv("DOB_DDMMYYYY", "17091999").strip()
EMAIL = os.getenv("EMAIL", "john@xyz.com").strip()
ROLL_NUMBER = os.getenv("ROLL_NUMBER", "ABCD123").strip()

def build_user_id() -> str:
    # Format required: full_name_ddmmyyyy (all lowercase)
    return f"{FULL_NAME}_{DOB_DDMMYYYY}"
