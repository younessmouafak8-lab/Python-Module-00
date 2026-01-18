def ft_count_harvest_recursive():
    day = int(input("Days until harvest: "))

    def ft_count_harvest_helper(count):
        if count == 0:
            return
        ft_count_harvest_helper(count - 1)
        print("Day", count)
    ft_count_harvest_helper(day)
    print("Harvest time!")
