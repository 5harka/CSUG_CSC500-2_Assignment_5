total_rainfall = 0
total_months = 0

years = int(input("Enter the number of years: "))

for year in range(1, years + 1):
    print(f"\nYear {year}")

    for month in range(1, 13):
        rainfall = float(input(f"Enter the inches of rainfall for month {month}: "))
        total_rainfall += rainfall
        total_months += 1

average_rainfall = total_rainfall / total_months

print("\nRainfall Summary")
print(f"Total number of months: {total_months}")
print(f"Total inches of rainfall: {total_rainfall}")
print(f"Average rainfall per month: {average_rainfall:.2f}")