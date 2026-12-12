# Created and owned by Shoukhin.
import argparse,json
from pathlib import Path
from core import run
def main():
    p=argparse.ArgumentParser();p.add_argument("input");p.add_argument("--volume",default=".");p.add_argument("--output");a=p.parse_args()
    try:
        with Path(a.input).open("rb") as f:b=f.read(2097153)
        if len(b)>2097152:raise ValueError("input limit")
        print(json.dumps(run(json.loads(b.decode()),a.volume,a.output),indent=2))
    except (ValueError,TypeError,KeyError,OSError):p.error("invalid local observation request")
if __name__=="__main__":main()
