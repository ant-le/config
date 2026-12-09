"""Parse publishable configuration; never inspect private native account state."""
import json
from pathlib import Path
import tomllib

ROOT = Path(__file__).resolve().parents[2]
for path in [ROOT / 'agents/mcp.json', ROOT / 'nvim/lazy-lock.json',
             *sorted((ROOT / 'agents/skills').rglob('*.json'))]:
    json.loads(path.read_text())
tomllib.loads((ROOT / 'mise.toml').read_text())
print('Publishable JSON/TOML configuration validated.')
