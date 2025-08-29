from fastapi import FastAPI
from fastapi.responses import JSONResponse
from typing import List

from .schemas import DataRequest, DataResponse
from . import config
from .utils import (
    is_numeric_token,
    is_alpha_token,
    is_single_special,
    split_even_odd,
    extract_alpha_chars_in_order,
    alternating_caps_from_reversed,
)

app = FastAPI(title="BFHL API", version="1.0.0")

@app.get("/")
def root():
    return {"message": "BFHL API is running. Use POST /bfhl"}

@app.post("/bfhl", response_model=DataResponse)
def bfhl(payload: DataRequest):
    try:
        if payload.data is None or not isinstance(payload.data, list):
            return JSONResponse(
                status_code=200,
                content={
                    "is_success": False,
                    "user_id": config.build_user_id(),
                    "email": config.EMAIL,
                    "roll_number": config.ROLL_NUMBER,
                    "odd_numbers": [],
                    "even_numbers": [],
                    "alphabets": [],
                    "special_characters": [],
                    "sum": "0",
                    "concat_string": "",
                    "error": "Invalid 'data' field. Expected a list."
                },
            )

        # Convert everything to strings for classification
        tokens: List[str] = [str(x) for x in payload.data]

        numeric_tokens = [t for t in tokens if is_numeric_token(t)]
        alpha_tokens = [t for t in tokens if is_alpha_token(t)]
        special_tokens = [t for t in tokens if is_single_special(t)]

        even_numbers, odd_numbers, total = split_even_odd(numeric_tokens)
        alphabets_upper = [t.upper() for t in alpha_tokens]

        alpha_chars = extract_alpha_chars_in_order(tokens)
        concat_string = alternating_caps_from_reversed(alpha_chars)

        resp = DataResponse(
            is_success=True,
            user_id=config.build_user_id(),
            email=config.EMAIL,
            roll_number=config.ROLL_NUMBER,
            odd_numbers=odd_numbers,
            even_numbers=even_numbers,
            alphabets=alphabets_upper,
            special_characters=special_tokens,
            sum=str(total),
            concat_string=concat_string,
        )
        return JSONResponse(status_code=200, content=resp.model_dump())
    except Exception as e:
        return JSONResponse(
            status_code=200,
            content={
                "is_success": False,
                "user_id": config.build_user_id(),
                "email": config.EMAIL,
                "roll_number": config.ROLL_NUMBER,
                "odd_numbers": [],
                "even_numbers": [],
                "alphabets": [],
                "special_characters": [],
                "sum": "0",
                "concat_string": "",
                "error": f"Exception: {str(e)}",
            },
        )
