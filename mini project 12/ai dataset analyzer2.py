import statistics


def get_dataset():
    return [12, 18, 25, 30, 35, 42, 50, 60]


def calculate_basic_stats(data):
    if not data:
        return None

    return {
        "count": len(data),
        "total": sum(data),
        "average": sum(data) / len(data),
        "minimum": min(data),
        "maximum": max(data)
    }


def calculate_median(data):
    if not data:
        return None

    return statistics.median(data)


def count_above_threshold(data, threshold):
    return len(list(filter(
        lambda value: value > threshold,
        data
    )))


def create_report(data, **options):
    stats = calculate_basic_stats(data)

    if stats is None:
        return "No data available to analyze."

    median = calculate_median(data)
    threshold = options.get("threshold", 30)
    above_threshold = count_above_threshold(data, threshold)

    return {
        **stats,
        "median": median,
        "threshold": threshold,
        "values_above_threshold": above_threshold
    }


def display_report(report):
    if isinstance(report, str):
        print(report)
        return

    print("\n===== AI DATASET ANALYZER =====")

    for key, value in report.items():
        print(f"{key.replace('_', ' ').title()}: {value}")


def main():
    dataset = get_dataset()

    report = create_report(
        dataset,
        threshold=30,
        category="sample data"
    )

    display_report(report)


if __name__ == "__main__":
    main()