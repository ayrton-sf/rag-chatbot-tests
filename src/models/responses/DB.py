from __future__ import annotations
from typing import List
from pydantic import BaseModel


class Document(BaseModel):
    category: str
    document: str
    id: str


class DBResult(BaseModel):
    results: List[Document]
