import json

def main():

    limits = {"small": 4000, "mid": 32000}
    text = json.dumps(limits)
    print(text, type(text))
    back = json.loads('{"model": "llama3.2:3b", "done": true, "count": 12}')
    print(back["done"], type(back["count"]))
    print(json.dumps(limits, indent=2))

if __name__ == "__main__":
    main()