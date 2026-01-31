import json

def read_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
    
def extract_keys(data, path=""):
    result = []
    
    if isinstance(data, dict):
        for key, value in data.items():
            new_path = f"{path}.{key}" if path else key
            result.append(new_path)
            result.extend(extract_keys(value, new_path)) # type: ignore
            
    elif isinstance(data, list):
        for item in data:
            result.extend(extract_keys(item, path)) # type: ignore
            
    return result

if __name__ == "__main__":
    data = read_json("sample.json")
    keys = extract_keys(data)
    
    for k in keys:
        print(k)