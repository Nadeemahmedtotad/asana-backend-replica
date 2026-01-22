from dataclasses import dataclass
from typing import Dict, Optional
import re

@dataclass
class OperationSpec:
    path: str
    method: str
    operation_id: str
    request_schema: Optional[dict]
    response_schema: Optional[dict]
    tags: list[str]


class APIRegistry:
    _operations: Dict[str, OperationSpec] = {}

    @classmethod
    def register(cls, operation: OperationSpec):
        key = f"{operation.method}:{operation.path}"
        cls._operations[key] = operation

    @classmethod
    def get(cls, method: str, path: str) -> Optional[OperationSpec]:
        return cls._operations.get(f"{method}:{path}")

    @classmethod
    def all(cls):
        return cls._operations.values()
    
    @classmethod
    def match(cls, method: str, path: str):
        """
        Match a request path against OpenAPI path templates.
        """
        for op in cls._operations.values():
            if op.method != method:
                continue

            # Convert OpenAPI path template to regex
            # /teams/{team_gid} -> ^/teams/[^/]+$
            pattern = "^" + re.sub(r"\{[^/]+\}", r"[^/]+", op.path) + "$"

            if re.match(pattern, path):
                return op

        return None

