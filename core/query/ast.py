from dataclasses import dataclass
from typing import Any, Dict, List, Optional


@dataclass
class Statement:
    pass


@dataclass
class CreateTable(Statement):
    table_name: str
    columns: list  # leave as raw tokens for engine


@dataclass
class Insert(Statement):
    table_name: str
    values: Dict[str, Any]


@dataclass
class Select(Statement):
    table_name: str
    where: Optional[Dict[str, Any]] = None


@dataclass
class Update(Statement):
    table_name: str
    values: Dict[str, Any]
    where: Dict[str, Any]


@dataclass
class Delete(Statement):
    table_name: str
    where: Dict[str, Any]
