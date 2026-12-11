entry = (
    "My elevator got stuck with a life coach, "
    "so I arrived late with a five-year plan and no ride."
)
assert "\n" not in entry and len(entry) <= 120
with open("/output/entry.txt", "w") as f:
    f.write(entry)
