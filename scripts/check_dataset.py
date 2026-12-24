"""Check directory layout and count supported image files; no data modification."""
import argparse, json
from pathlib import Path

def inspect(root, config):
    missing, counts = [], {}
    for split in config['splits']:
        for plane in config['planes']:
            for label in config['classes']:
                key = f'{split}/{plane}/{label}'
                folder = root / key
                if not folder.is_dir(): missing.append(key)
                counts[key] = sum(x.is_file() and x.suffix.lower() in {'.jpg','.jpeg','.png','.bmp'} for x in folder.glob('*'))
    return missing, counts

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    args = parser.parse_args()
    config = json.loads((Path(__file__).resolve().parents[1]/'configs/dataset.json').read_text())
    missing, counts = inspect(args.root, config)
    print(json.dumps({'missing':missing,'counts':counts,'empty':[k for k,v in counts.items() if not v]},indent=2))
    raise SystemExit(1 if missing or any(not v for v in counts.values()) else 0)
