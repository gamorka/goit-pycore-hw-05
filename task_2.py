import re 
from typing import Callable, Generator
def generate_numbers(text: str) -> Generator[float, None, None]:
    """Yield every standalone decimal number found in the text. """
    pattern = r"(?<!\S)\d+\.\d+(?=[.,!?;:]?(?:\s|$))"

    for match in re.finditer(pattern, text):
        yield float(match.group())
def sum_profit(text:str, func: Callable) -> float:
    """Return the sum of all numbers produced by the generator func."""
    return sum(func(text))
text = ("20.12 or 20.2and 12.28 . 333. and 2.9 or 0.2 and 2 "
        "or4.4 and 5.5.")

total_income = sum_profit(text, generate_numbers)
print(f"Загальна сума: {total_income}")