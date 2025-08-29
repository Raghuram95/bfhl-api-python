from pydantic import BaseModel
from typing import List, Any, Optional

class DataRequest(BaseModel):
    data: List[Any]

class DataResponse(BaseModel):
    is_success: bool
    user_id: str
    email: str
    roll_number: str
    odd_numbers: List[str]
    even_numbers: List[str]
    alphabets: List[str]
    special_characters: List[str]
    sum: str
    concat_string: str
    error: Optional[str] = None
