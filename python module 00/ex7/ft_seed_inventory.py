def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit == "packets":
        print(f"{seed_type}: {quantity} packets avaible")
    if unit == "grams":
        print(f"{seed_type}: {quantity} grams total")
    if unit == "area":
        print(f"{seed_type}: {quantity} square meters")
