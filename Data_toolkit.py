# Data Processing Toolkit
# Reusable functions for summarising and comparing lists of numbers.

from statistics import quantiles


# Count how many values are in the dataset
def count_values(numbers):
    return len(numbers)


# Average: the total divided by the count
def calculate_mean(numbers):
    return sum(numbers) / count_values(numbers)


# Median: the middle value once the numbers are sorted
def calculate_median(numbers):
    ordered = sorted(numbers)
    middle = len(ordered) // 2

    if len(ordered) % 2 == 1:
        return ordered[middle]

    # Even count: average the two middle values
    return (ordered[middle - 1] + ordered[middle]) / 2


# Range: highest value minus lowest value
def calculate_range(numbers):
    return max(numbers) - min(numbers)


# Outliers using the IQR rule, which catches unusually high AND low values.
# The IQR is the spread of the middle half of the data.
def find_outliers(numbers):
    if count_values(numbers) < 4:
        return []  # too few values to judge

    q1, _, q3 = quantiles(numbers, n=4, method="inclusive")
    iqr = q3 - q1
    lower_limit = q1 - 1.5 * iqr
    upper_limit = q3 + 1.5 * iqr

    return [n for n in numbers if n < lower_limit or n > upper_limit]


# Print a summary of one dataset
def show_report(numbers):
    if not numbers:
        print("\nNo data to report.")
        return

    print("\n===== DATA REPORT =====")
    print("Values   :", numbers)
    print("Count    :", count_values(numbers))
    print("Mean     :", round(calculate_mean(numbers), 2))
    print("Median   :", calculate_median(numbers))
    print("Highest  :", max(numbers))
    print("Lowest   :", min(numbers))
    print("Range    :", calculate_range(numbers))
    print("Outliers :", find_outliers(numbers))
    print("=======================")


# Compare the sizes and averages of two datasets
def compare_datasets(data1, data2):
    if not data1 or not data2:
        print("\nBoth datasets need at least one value.")
        return

    size1, size2 = count_values(data1), count_values(data2)
    mean1, mean2 = calculate_mean(data1), calculate_mean(data2)

    print("\n===== COMPARISON =====")
    print("Dataset 1: count =", size1, "| mean =", round(mean1, 2))
    print("Dataset 2: count =", size2, "| mean =", round(mean2, 2))

    if size1 > size2:
        print("Dataset 1 has more values.")
    elif size2 > size1:
        print("Dataset 2 has more values.")
    else:
        print("Both datasets have the same number of values.")

    if mean1 > mean2:
        print("Dataset 1 has a higher average.")
    elif mean2 > mean1:
        print("Dataset 2 has a higher average.")
    else:
        print("Both datasets have the same average.")


# Test the toolkit. This part runs only when the file is run directly,
# so other projects can import the functions without printing anything.
if __name__ == "__main__":
    test_sets = [
        [12, 15, 18, 20, 22, 100],
        [5, 10, 15, 20],
        [100, 110, 95, 90],
        [8, 9, 10, 250],
    ]

    for dataset in test_sets:
        show_report(dataset)

    compare_datasets([10, 20, 30, 40], [50, 60, 70])