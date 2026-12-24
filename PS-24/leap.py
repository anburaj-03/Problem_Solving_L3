years = [2000, 2004, 1900, 2023, 2024]

for i in range(len(years)):
    if years[i] % 400 == 0 or (years[i] % 4 == 0 and years[i] % 100 != 0):
        print(years[i])