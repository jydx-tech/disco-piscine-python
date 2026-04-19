def ft_count_harvest_recursive():
    day = int(input("Days until harvest: "))

    def count(current):
        if current > day:
            print("Harvest time!")
            return
        else:
            print("Day", current)
            count(current + 1)
    count(1)
