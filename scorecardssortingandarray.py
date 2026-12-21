def get_scores():
    """Collect team/player names and scores from the user."""
    leaderboard = []
    print("Enter player/team names and scores (type 'done' to finish):")

    while True:
        name = input("Player/Team Name: ").strip()
        if name.lower() == "done":
            break
        if not name:
            print("Name cannot be empty. Try again.")
            continue

        try:
            score = float(input(f"Score for {name}: "))
            # Store as a tuple (name, score) inside the list (array)
            leaderboard.append((name, score))
        except ValueError:
            print("Invalid score. Please enter a numeric value.")

    return leaderboard


def sort_builtin(data):
    """Sort scores in descending order using Python's sorted() and a lambda function."""
    return sorted(data, key=lambda x: x[1], reverse=True)


def sort_bubble(data):
    """Manual Bubble Sort (descending) to demonstrate sorting algorithm mechanics."""
    arr = data.copy()  # Avoid mutating the original list
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j][1] < arr[j + 1][1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def display_leaderboard(ranked_data):
    """Print the ranked leaderboard in a formatted table."""
    if not ranked_data:
        print("\nNo scores entered.")
        return

    print("\n" + "=" * 38)
    print(f"{'RANK':<6} {'PLAYER / TEAM':<20} {'SCORE':>10}")
    print("=" * 38)

    for rank, (name, score) in enumerate(ranked_data, start=1):
        formatted_score = int(score) if score.is_integer() else round(score, 2)
        print(f"{rank:<6} {name:<20} {formatted_score:>10}")

    print("=" * 38)


def main():
    scores = get_scores()

    ranked_scores = sort_builtin(scores)

    display_leaderboard(ranked_scores)


if __name__ == "__main__":
    main()