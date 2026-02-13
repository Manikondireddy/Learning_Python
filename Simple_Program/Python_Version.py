#Python version
import sys

version = sys.version_info

print(f"Running Python {version.major}.{version.minor}.{version.micro}")

if version.major >= 3:
    print("You are using Python 3 ✅")
else:
    print("You are using Python 2 ❌")

