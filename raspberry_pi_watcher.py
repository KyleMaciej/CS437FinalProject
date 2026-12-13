import os
import time
import json
import difflib
from datetime import datetime
from watchdog.observers.polling import PollingObserver
from watchdog.events import PatternMatchingEventHandler
from constants import (
    PATH_TO_REPO,
    FILE_DIFF_LOG,
    DATA_FOLDER,
    DATE_FORMAT,
    TIME_FORMAT
)


class PyDiffHandler(PatternMatchingEventHandler):
    def __init__(self, watch_dir):
        super().__init__(patterns=["*.py"], ignore_directories=True)
        self.file_cache = {}
        self._cache_existing_files(watch_dir)

    def _read_lines(self, filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                return f.readlines()
        except Exception:
            return []

    def _cache_existing_files(self, watch_dir):
        for root, _, files in os.walk(watch_dir):
            for file in files:
                if file.endswith(".py"):
                    full_path = os.path.join(root, file)
                    self.file_cache[full_path] = self._read_lines(full_path)

    def on_modified(self, event):
        new_lines = self._read_lines(event.src_path)
        old_lines = self.file_cache.get(event.src_path, [])
        
        file_name = event.src_path.split("/")[-1]
        

        if new_lines != old_lines:
            diff = list(difflib.unified_diff(
                old_lines,
                new_lines,
                fromfile="before",
                tofile="after",
                n=1
            ))
            if diff:
                lines_added = sum(
                    1 for line in diff if line.startswith("+") and not line.startswith("+++")
                )
                lines_removed = sum(
                    1 for line in diff if line.startswith("-") and not line.startswith("---")
                )
                lines_changed = lines_added + lines_removed
                diff_text = "".join(diff).strip()
                right_now = datetime.now()
                current_time = right_now.strftime(TIME_FORMAT)
                current_date = right_now.strftime(DATE_FORMAT)
                with open(f"{DATA_FOLDER}/{FILE_DIFF_LOG}", "a", encoding='utf-8') as f:
                    f.write(
                        json.dumps(
                            {
                                "date": current_date,
                                "time": current_time,
                                "file": file_name,
                                "lines_changed": lines_changed,
                                "message": diff_text
                            }
                        ) + "\n"
                    )
                    f.flush()
            self.file_cache[event.src_path] = new_lines


if __name__ == "__main__":
    event_handler = PyDiffHandler(PATH_TO_REPO)
    observer = PollingObserver(timeout=1.0)
    observer.schedule(event_handler, PATH_TO_REPO, recursive=True)
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
    