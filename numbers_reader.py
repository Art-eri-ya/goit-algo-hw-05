from typing import Callable
import re

#finding and iterating the numbers in the text
def numbers_generator(text: str):
    #pattern that ensures that number is real and separated with spaces on both sides
    pattern = r'(?:^|(?<=\s))[+-]?\d+(?:\.\d+)?(?=$|\s)'
    matches = re.findall(pattern, text)
    if matches:
        #main iteration
        for match in matches:
            yield float(match)

#summing the revenues form the numbers_generator()
def sum_profit(text: str, func: Callable):
    return sum(func(text))

#check
text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
total_income = sum_profit(text, numbers_generator)
print(f"Загальний дохід: {total_income}")
