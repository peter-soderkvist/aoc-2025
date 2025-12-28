import logging

from days import Day1


DAYS = [
    Day1,
]


def main():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

    for day in DAYS:
        with open(f"days/data/test_data_{day.__name__}.txt") as f:
            input_data = f.read()

            print(f"----- {day.__name__}: Part 1 - Test Data -----")
            day(log_level=logging.DEBUG).part1(
                input_data=input_data
            )
            print(f"----- {day.__name__}: Part 2 - Test Data -----")
            day(log_level=logging.DEBUG).part2(
                input_data=input_data
            )   

        with open(f"days/data/input_data_{day.__name__}.txt") as f:
            input_data = f.read()   

            print(f"----- {day.__name__}: Part 1 - Input Data -----")
            day().part1(
                input_data=input_data
            )   

            print(f"----- {day.__name__}: Part 2 - Input Data -----")
            day().part2(
                input_data=input_data
            )


if __name__ == "__main__":
    main()
