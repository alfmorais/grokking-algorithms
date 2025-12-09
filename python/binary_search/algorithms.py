from logging import INFO, basicConfig, getLogger
from time import time

logger = getLogger(__name__)
basicConfig(level=INFO)


class BinarySearchAlgorithms:
    def __init__(self) -> None:
        self.__ordered_list: list = sorted(self.__read_file())

    @property
    def ordered_list(self) -> list:
        return self.__ordered_list

    def __read_file(self) -> list:
        file_path = "python/binary_search/aleatory_numbers.txt"
        with open(file_path, "r", encoding="utf-8") as file:
            return [int(line.strip()) for line in file.readlines()]

    def execute(self, value: int) -> int:
        loop_count = 1
        first_index = 0
        last_index = len(self.__ordered_list) - 1

        while first_index <= last_index:
            logger.info(f"Loop count: {loop_count}")
            loop_count += 1
            middle_index = (first_index + last_index) // 2
            middle_value = self.__ordered_list[middle_index]

            if middle_value == value:
                return middle_index
            elif middle_value < value:
                first_index = middle_index + 1
            else:
                last_index = middle_index - 1

        return -1


if __name__ == "__main__":
    start_time = time()

    binary_search = BinarySearchAlgorithms()
    result_index = binary_search.execute(1965)
    logger.info(f"Result: {result_index}")

    end_time = time()
    delta = (end_time - start_time) * 1000
    logger.info(f"Execution time: {delta:.6f} ms")
