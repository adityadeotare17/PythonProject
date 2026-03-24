# Take input prices
prices = tuple(map(int, input("Enter prices separated by space: ").split()))

# a) Total number of items sold
print("Total items sold:", len(prices))

# b) Cheapest item
print("Cheapest item price:", min(prices))

# c) Costliest item
print("Costliest item price:", max(prices))

# d) Prices in ascending order
print("Prices in ascending order:", tuple(sorted(prices)))

# e) Number of costliest items sold
max_price = max(prices)
count = prices.count(max_price)
print("Number of costliest items sold:", count)