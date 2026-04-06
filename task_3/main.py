import sys

def parse_log_line(line: str) -> dict:
    try:
        parts = line.split(" ",3)
        if len(parts) < 4:
            return {}
        info_dict = {"date": parts[0], "time": parts[1], "level": parts[2], "message": parts[3]}
        return info_dict
    except IndexError:
        return {}

def load_logs(file_path: str) -> list:
    try:
        logs = []
        with open(file_path, "r") as f:
            for line in f:
                parsed = parse_log_line(line.strip())
                if parsed:
                    logs.append(parsed)
        return logs
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return []
    except Exception as e:
        print(e)

def filter_logs_by_level(logs: list, level: str) -> list:
    return list(filter(lambda x: x["level"] == level, logs))
    #return [log for log in logs if log["level"] == level]

def count_logs_by_level(logs: list) -> dict:
    count_dict = {}
    for log in logs:
        count_dict[log["level"]] = count_dict.get(log["level"], 0) + 1
    return count_dict

def display_log_counts(counts: dict):
    print(f"{'Level':<10} | {'Count':<5}")
    print("-" * 18)

    for level, count in counts.items():
        print(f"{level:<10} | {count:<5}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        path = sys.argv[1]
        logs = load_logs(path)

        if not logs:
            sys.exit()

        counts = count_logs_by_level(logs)
        display_log_counts(counts)

        if len(sys.argv) > 2:
            level_to_filter = sys.argv[2].upper()  # Convert to upper to match log format
            filtered_logs = filter_logs_by_level(logs, level_to_filter)

            #Display the details for that level
            print(f"\nDetails of logs for the level '{level_to_filter}':")
            for log in filtered_logs:
                print(f"{log['date']} {log['time']} - {log['message']}")

    else:
        print("Usage: python main.py [path_to_file] [optional_level]")
