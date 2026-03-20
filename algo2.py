
def find_median_sorted_arrays(A, B):
    if len(A) > len(B):
        A, B = B, A
    n, m = len(A), len(B)
    low, high = 0, n
    steps = []
    while low <= high:
        partitionA = (low + high) // 2
        partitionB = (n + m + 1) // 2 - partitionA
        maxLeftA = float('-inf') if partitionA == 0 else A[partitionA - 1]
        minRightA = float('inf') if partitionA == n else A[partitionA]
        maxLeftB = float('-inf') if partitionB == 0 else B[partitionB - 1]
        minRightB = float('inf') if partitionB == m else B[partitionB]
        steps.append({
            "partitionA": partitionA,
            "partitionB": partitionB,
            "maxLeftA": maxLeftA,
            "minRightA": minRightA,
            "maxLeftB": maxLeftB,
            "minRightB": minRightB
        })

        if maxLeftA <= minRightB and maxLeftB <= minRightA:
            if (n + m) % 2 == 0:
                median = (max(maxLeftA, maxLeftB) + min(minRightA, minRightB)) / 2
            else:
                median = max(maxLeftA, maxLeftB)
            return median, steps
        elif maxLeftA > minRightB:
            high = partitionA - 1
        else:
            low = partitionA + 1
    raise ValueError("Input arrays are not sorted properly.")
A = [1, 3, 8]
B = [7, 9, 10, 11]
median, steps = find_median_sorted_arrays(A, B)
output = []
output.append("Median of Two Sorted Arrays\n")
output.append(f"Array A: {A}")
output.append(f"Array B: {B}")
output.append(f"Size of A: {len(A)}")
output.append(f"Size of B: {len(B)}\n")
output.append("Intermediate Partition Steps:\n")
output.append(f"{'Step':<5}{'pA':<5}{'pB':<5}{'maxLA':<10}{'minRA':<10}{'maxLB':<10}{'minRB':<10}")
for i, step in enumerate(steps):
    output.append(f"{i+1:<5}{step['partitionA']:<5}{step['partitionB']:<5}"                  f"{step['maxLeftA']:<10}{step['minRightA']:<10}"                  f"{step['maxLeftB']:<10}{step['minRightB']:<10}")
output.append(f"\nFinal Median: {median}")
output.append("\nTime Complexity: O(log(min(n, m)))")
for line in output:
    print(line)
with open("median_sorted_arrays_output.txt", "w") as f:
    for line in output:
        f.write(line + "\n")

print("\nOutput saved to 'median_sorted_arrays_output.txt'")