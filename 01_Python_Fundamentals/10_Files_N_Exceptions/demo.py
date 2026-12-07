from pathlib import Path
import json

path = Path("fav_number.json")

content = json.loads(path.read_text())
print(content)