# fix_the_stats.py
# Count failed logins and the average session length.

events = ["FAILED", "SUCCESS", "FAILED", "SUCCESS", "SUCCESS"]
minutes = [0, 30, 0, 15, 45]

# Bug 1: failed = 0 was inside the loop, resetting the counter on every pass.
failed = 0
for event in events:
    if event == "FAILED":
        failed += 1
print(f"Failed logins: {failed}")

total = 0
count = 0
for value in minutes:
    if value > 0:
        total += value
        count += 1
# Bug 2: print was indented inside the loop and if block, so it repeated every pass.
# Bug 3: // gives an integer (30), while / is needed for an exact float average (30.0).
print(f"Average session: {total / count} minutes")

# Bug 4: range(1, 4) stops at 3 because of off-by-one behavior; range(1, 5) includes 4.
for level in range(1, 5):
    print(f"Level {level}")
