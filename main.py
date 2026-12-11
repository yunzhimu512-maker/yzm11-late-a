entry = "My elevator got stuck with a life coach, so I arrived late with a five-year plan and no ride."
assert "\n" not in entry and len(entry) <= 120
open("/output/entry.txt", "w").write(entry)
