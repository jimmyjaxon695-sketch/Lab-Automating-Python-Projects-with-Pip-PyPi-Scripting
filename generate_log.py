from datetime import datetime
import os


def generate_log(entries):
    if not isinstance(entries, list):
        raise ValueError(f"Expected a list, got {type(entries).__name__}")

    date_str = datetime.now().strftime("%Y%m%d")
    filename = f"log_{date_str}.txt"

    with open(filename, "w") as f:
        for entry in entries:
            f.write(str(entry) + "\n")

    print(f"Log file created: {filename}")
    return filename


if __name__ == "__main__":
    sample = [
        "Task added: Write unit tests",
        "Task completed: Set up virtual environment",
        "Task added: Push to GitHub",
    ]
    generate_log(sample)
