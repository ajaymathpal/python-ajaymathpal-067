regions = {}
n = int(input("Enter number of regions: "))

for i in range(n):
    name = input("Enter region name: ")
    pm25 = float(input("Enter PM2.5: "))
    pm10 = float(input("Enter PM10: "))
    co2 = float(input("Enter CO2: "))
    regions[name] = (pm25, pm10, co2)

max_pm25 = 0
max_region = ""

for r in regions:
    pm25, pm10, co2 = regions[r]
    if pm25 > max_pm25:
        max_pm25 = pm25
        max_region = r

print("Region with highest PM2.5 level:", max_region, "-", max_pm25)
