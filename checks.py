import mailroom

assert mailroom.count_all() == 24
assert mailroom.count_group("tea-curious") == 8
assert mailroom.count_group("gift-buyers") == 8
assert mailroom.count_group("daily-drinkers") == 8
assert mailroom.count_by_group() == {"tea-curious": 8, "gift-buyers": 8, "daily-drinkers": 8}
assert mailroom.count_joined_since("2026-10-01") == 12

print("All checks passed.")
