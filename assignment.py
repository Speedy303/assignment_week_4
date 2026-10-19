def classify(value):
    if value < 118:
        return "Below range"
    elif 118<=value <= 122:
        return "In range"
    else:
        return "Above range"

 
count = int(input("Enter the number of candles: ")) 
total = 0
below = 0
in_range = 0
above = 0
for n in range(count):
    candle_height =int(input("Enter the candle height: "))
    total += candle_height
    print(classify(candle_height))
    if classify(candle_height) == "Below range":
        below += 1
    elif classify(candle_height) == "In range":
        in_range += 1
    else:
        above += 1
def calculate_average(total, count):
    return total / count
average_height = calculate_average(total,count)
print(f"Total height: {total} mm")
print(f"Average height: {average_height} mm")
print(f"Below range: {below}")
print(f"In range: {in_range}")
print(f"Above range: {above}")
