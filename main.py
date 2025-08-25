import pdfplumber
import toml


with open("config.toml", "r", encoding="utf-8") as file:
    config = toml.load(file)