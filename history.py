import json
from datetime import datetime
from pathlib import Path



def save_to_history(mode, user_input, output):
    try:
        Path("logs").mkdir(parents=True, exist_ok=True)
        ts = datetime.now().isoformat()
        record = {
            "ts": ts,
            "mode": mode,
            "input": user_input,
            "output": output,
        }
        line = json.dumps(record, ensure_ascii=False)
        f = open("logs/history.jsonl", "a", encoding="utf-8")
        f.write(line + "\n")
        f.close()
    except OSError:
        print("Failed to save history")


