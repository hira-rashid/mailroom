import mailroom

assert mailroom.count_all() == 24
assert mailroom.count_group("tea-curious") == 8
assert mailroom.count_group("gift-buyers") == 8
assert mailroom.count_group("daily-drinkers") == 8

print("All checks passed.")
