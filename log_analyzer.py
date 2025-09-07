from collections import Counter
from datetime import datetime
import re
import os

LOG_ANALYZER_RESULT_PATH = "results\\log_analyzer_results"

def analyze_auth_log():
    file_path = input("Enter path to log file: ")
    failed_ips = []
    invalid_user_ips = []

    with open(file_path, "r") as f:
        for line in f:
            if "Failed password" in line:
                ip = re.search(r"from (\d+\.\d+\.\d+\.\d+)", line)
                if ip:
                    failed_ips.append(ip.group(1))
            elif "Invalid user" in line:
                ip = re.search(r"from (\d+\.\d+\.\d+\.\d+)", line)
                if ip:
                    invalid_user_ips.append(ip.group(1))

    # Count top offenders
    top_failed = Counter(failed_ips).most_common(5)
    top_invalid = Counter(invalid_user_ips).most_common(5)

    print("\nTop Failed Login IPs:")
    for ip, count in top_failed:
        print(f"{ip} - {count} times")

    print("\nTop Invalid User IPs:")
    for ip, count in top_invalid:
        print(f"{ip} - {count} times")

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"analyzer_results-{timestamp}"
    filepath = os.path.join(LOG_ANALYZER_RESULT_PATH, filename+".txt")
    with open(filepath, "w") as f:
        f.write("Top Failed Login IPs: \n")
        f.writelines(f"{ip} - {count} times \n" for ip, count in top_failed)
        f.write("\nTop Invalid User IPs: \n")
        f.writelines(f"{ip} - {count} times \n" for ip, count in top_invalid)

