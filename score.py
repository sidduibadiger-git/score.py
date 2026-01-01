def calculate_sum(scores):
    return sum(scores)

def calculate_average(scores):
    if len(scores) == 0:
        return 0
    return sum(scores) / len(scores)

def get_max(scores):
    if len(scores) == 0:
        return None
    return max(scores)

def get_min(scores):
    if len(scores) == 0:
        return None
    return min(scores)

def get_scores_from_input():
    return list(map(int, input("Enter scores separated by space: ").split()))

def main():
    scores = get_scores_from_input()
    print("Scores:", scores)
    print("Sum:", calculate_sum(scores))
    print("Average:", calculate_average(scores))
    print("Maximum:", get_max(scores))
    print("Minimum:", get_min(scores))

if __name__ == "__main__":
    main()
