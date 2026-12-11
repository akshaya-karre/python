print("====================================")
print("       AI DATASET ANALYZER")
print("====================================")

# Fictional AI prediction scores
scores = [0.92, 0.75, 0.88, 0.45, 0.96,
          0.67, 0.81, 0.55, 0.90, 0.72]

total = 0
high_confidence = 0

highest = scores[0]
lowest = scores[0]

print("\nAnalyzing prediction scores...\n")

# Process each score
for score in scores:

    total += score

    if score >= 0.80:
        high_confidence += 1

    if score > highest:
        highest = score

    if score < lowest:
        lowest = score

# Calculate average
average = total / len(scores)

# Display report
print("Total records:", len(scores))
print("High-confidence predictions:", high_confidence)
print("Average score:", round(average, 2))
print("Highest score:", highest)
print("Lowest score:", lowest)

print("\nAnalysis completed!")