import toml
from dataclasses import dataclass

config = {}
with open("config.toml", "r", encoding="utf-8") as file:
    config = toml.load(file)

@dataclass
class Result:
    title: str
    summary: str
    path: str=""