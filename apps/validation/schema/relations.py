from dataclasses import dataclass


@dataclass(frozen=True)
class Relation:
    source: str
    target: str
    kind: str  # "fk" or "m2m"
