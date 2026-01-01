# Program to accept array of scores and calculate sum, average, max and min

scores = list(map(int, input("Enter scores separated by space: ").split()))

total = sum(scores)
average = total / len(scores)
maximum = max(scores)
minimum = min(scores)

print("Scores:", scores)
print("Sum of scores:", total)
print("Average score:", average)
print("Maximum score:", maximum)
print("Minimum score:", minimum)
