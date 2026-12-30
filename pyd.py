
from pydantic import BaseModel
from typing import Optional

class Emp_model(BaseModel):
    emp_id: int
    name: str
    salary: float
    dep: str
    mobile: str

   


class update_emp(BaseModel):
    emp_id: int
    name: Optional[str] = None
    salary: Optional[float] = None
    dep: Optional[str] = None
    mobile: Optional[str] = None


class Emp_response(BaseModel):
    emp_id: int
    name: str
    salary: float
    dep: str
    mobile: str
    image_url: Optional[str] = None