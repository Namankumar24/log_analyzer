
# Python Security Log Analyzer
log_file = "security.log"
failed_attempts = 0
failed_ips = {}

# Threshold for suspicious activity
ALERT_THRESHOLD = 3

# Read the log file
with open(log_file, "r") as file:
    for line in file:

        # Detect failed login attempts
        if "FAILED_LOGIN" in line:
            failed_attempts += 1

            # Extract IP address
            parts = line.split()
            ip_address = parts[-1]

            # Count attempts from each IP
            if ip_address in failed_ips:
                failed_ips[ip_address] += 1
            else:
                failed_ips[ip_address] = 1

# Display security report
print("===================================")
print("       SECURITY LOG ANALYZER")
print("===================================")

print(f"\nTotal Failed Login Attempts: {failed_attempts}")

print("\nFailed Login Attempts by IP:")

for ip, count in failed_ips.items():
    print(f"{ip} -> {count} failed attempts")

# Detect suspicious IP addresses
print("\nSecurity Alerts:")

suspicious_found = False

for ip, count in failed_ips.items():

    if count >= ALERT_THRESHOLD:
        print(f"[ALERT] Suspicious IP detected: {ip}")
        print(f"        Reason: {count} failed login attempts")
        suspicious_found = True

if not suspicious_found:
    print("No suspicious IP activity detected.")

print("\n===================================")