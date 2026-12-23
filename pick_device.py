import json, subprocess, sys

out = subprocess.run(["xcrun", "simctl", "list", "devices", "available", "-j"],
                     capture_output=True, text=True).stdout
d = json.loads(out)

# runtime keys look like com.apple.CoreSimulator.SimRuntime.iOS-26-5
# device names look like "iPhone 17 Pro" — filter on the DEVICE name, not the runtime key
cands = []
for rt, devs in d.get("devices", {}).items():
    if "iOS-" not in rt:
        continue
    ver = rt.split("iOS-")[-1]
    for dev in devs:
        name = dev.get("name", "")
        if dev.get("isAvailable") and name.startswith("iPhone"):
            cands.append((ver, dev["udid"], name))

cands.sort()
if not cands:
    print("", end="")
    sys.exit(0)

ver, udid, name = cands[-1]
print("picked: %s on iOS %s (%s)" % (name, ver, udid), file=sys.stderr)
print(udid, end="")
