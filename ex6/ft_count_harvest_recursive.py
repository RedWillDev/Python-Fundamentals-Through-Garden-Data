def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))

    def count(first_day: int, last_day: int) -> None:
        if first_day > last_day:
            return
        if first_day == last_day:
            print("Day", first_day)
            return
        middle_day = (first_day + last_day) // 2
        count(first_day, middle_day)
        count(middle_day + 1, last_day)

    count(1, days)
    print("Harvest time!")
