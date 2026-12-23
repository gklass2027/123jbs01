import json, subprocess, sys

out = subprocess.run(["xcrun", "simctl", "list", "devices", "available", "-j"],
                     capture_output=True, text=True).stdout
d = json.loads(out)
best = None
for rt, devs in d.get("devices", {}).items():
    if "iPhone" not in rt:
        continue
    for dev in devs:
        if dev.get("isAvailable"):
            best = dev["udid"]
            print("picked runtime:", rt, file=sys.stderr)
print(best or "", end="")
