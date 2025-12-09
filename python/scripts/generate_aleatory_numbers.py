import random
from logging import INFO, basicConfig, getLogger

logger = getLogger(__name__)
basicConfig(level=INFO)


def generate_aleatory_numbers(
    quantity: int,
    max_limit: int,
    file: str,
) -> None:
    """
    Generates a file containing 'quantity' unique random numbers,
    between 0 and max_limit, ensuring they are not sequential.
    """
    numbers = random.sample(range(max_limit + 1), quantity)
    random.shuffle(numbers)

    with open(file, "w", encoding="utf-8") as f:
        for n in numbers:
            f.write(f"{n}\n")

    logger.info(
        f"File {file} generated with {quantity} unique random numbers."
    )


if __name__ == "__main__":
    generate_aleatory_numbers(
        quantity=500_000,
        max_limit=500_000,
        file="aleatory_numbers.txt",
    )
