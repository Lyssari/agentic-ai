import sys
import json
from math import sqrt


def main():
    print(sqrt(16))
    print(sys.version_info.major)
    print(json.dumps({"ready": True}))


if __name__ == "__main__":
    main()