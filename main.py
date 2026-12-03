LINE = "Sorry I'm late: I followed a GPS that said 'recalculating' so many times it now has a podcast."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
