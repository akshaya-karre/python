print("AI DATASET TAG ORGANIZER")
print("------------------------")

# Get tags from the user
dataset1_input = input(
    "Enter Dataset 1 tags (comma separated): "
)

dataset2_input = input(
    "Enter Dataset 2 tags (comma separated): "
)

# Convert input into tuples
dataset1_tuple = tuple(
    tag.strip().lower()
    for tag in dataset1_input.split(",")
    if tag.strip()
)

dataset2_tuple = tuple(
    tag.strip().lower()
    for tag in dataset2_input.split(",")
    if tag.strip()
)

# Convert tuples into sets
dataset1 = set(dataset1_tuple)
dataset2 = set(dataset2_tuple)

# Set operations
all_tags = dataset1 | dataset2
common_tags = dataset1 & dataset2
only_dataset1 = dataset1 - dataset2
only_dataset2 = dataset2 - dataset1

# Display results
print("\n--- RESULTS ---")

print("Dataset 1 original tags:", dataset1_tuple)
print("Dataset 2 original tags:", dataset2_tuple)

print("\nDataset 1 unique tags:", sorted(dataset1))
print("Dataset 2 unique tags:", sorted(dataset2))

print("\nAll unique tags:", sorted(all_tags))
print("Common tags:", sorted(common_tags))

print("Only Dataset 1:", sorted(only_dataset1))
print("Only Dataset 2:", sorted(only_dataset2))

print("\nTotal unique tags:", len(all_tags))

print("\nTag organization completed!")
