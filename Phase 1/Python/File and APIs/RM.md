# Module 9: File I/O and APIs (about 75 min)

**Files:** create `m09_files.py`, `m09_api.py`, and `task09.py`. Put them in a subfolder such as `py_day1/m09_data/` for the files you generate, and add that folder to `.gitignore`. Each part has a **Think first** box, so write down your prediction before you run the code.

## Why it matters

Variables vanish when a program ends. Files make data permanent: logs, settings, saved work, reports, and datasets. APIs are the same idea over the network: instead of reading a file on your disk, you ask a server for data, and it usually answers in JSON (Module 10). This module connects directly to the rest of the course:

- Module 8 errors become real here, because files go missing and the network fails.
- Module 10 JSON files are just text files with structure.
- The capstone saves its state to disk.

## Part 1: Opening files and modes

**Concept:** `open(path, mode, encoding=...)` returns a file object. The **mode** decides what you can do.

| Mode | Meaning | If the file exists | If it doesn't |
|---|---|---|---|
| `"r"` | read (default) | reads it | `FileNotFoundError` |
| `"w"` | write | **erases it first** | creates it |
| `"a"` | append | adds to the end | creates it |
| `"x"` | exclusive create | `FileExistsError` | creates it |
| `"r+"` | read and write | keeps content | `FileNotFoundError` |
| `"b"` | add for binary (`"rb"`, `"wb"`) | | |

```python
# --- 1A: write, then read ---
f = open("notes.txt", "w", encoding="utf-8")
f.write("Line one\n")           # write() does NOT add a newline for you
f.write("Line two\n")
f.close()                       # forgetting this can lose data

f = open("notes.txt", "r", encoding="utf-8")
print(f.read())
f.close()

# --- 1B: the better way: with ---
with open("notes.txt", "r", encoding="utf-8") as f:
    content = f.read()
print(f.closed)                 # True: closed automatically, even after an error
print(content)
```

`with` calls `close()` for you, even if an exception happens inside the block. Treat `with open(...)` as the only normal way to open a file. Always pass `encoding="utf-8"`.

**Think first:** What does `open("notes.txt", "w")` do to the file you just created, *before you write anything*? Try it, then check the file size.

## Part 2: Reading

```python
# Create a sample file first
with open("poem.txt", "w", encoding="utf-8") as f:
    f.write("first line\nsecond line\n\nfourth line after a blank\n")

# --- 2A: read(): whole file as ONE string ---
with open("poem.txt", encoding="utf-8") as f:     # "r" is the default
    text = f.read()
print(repr(text))               # look at the \n characters
print(len(text))

# --- 2B: read(n): n characters ---
with open("poem.txt", encoding="utf-8") as f:
    print(repr(f.read(5)))      # 'first'
    print(repr(f.read(5)))      # ' line', the position advances

# --- 2C: readline(): one line at a time ---
with open("poem.txt", encoding="utf-8") as f:
    print(repr(f.readline()))
    print(repr(f.readline()))

# --- 2D: readlines(): list of all lines (each keeps its \n) ---
with open("poem.txt", encoding="utf-8") as f:
    lines = f.readlines()
print(lines)

# --- 2E: loop over the file: best for big files (one line in memory at a time) ---
with open("poem.txt", encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        line = line.rstrip("\n")            # remove the trailing newline
        if not line.strip():
            continue                        # skip blank lines
        print(f"{number}: {line}")

# --- 2F: read() then read() again: the file pointer ---
with open("poem.txt", encoding="utf-8") as f:
    a = f.read()
    b = f.read()                # '' because the pointer is at the end
    print(len(a), len(b))
    f.seek(0)                   # rewind to the start
    print(len(f.read()))
    print(f.tell())             # current position
```

| Method | Returns | Best for |
|---|---|---|
| `f.read()` | one string | small files |
| `f.readline()` | one line | step-by-step parsing |
| `f.readlines()` | list of lines | small files you need as a list |
| `for line in f` | one line per loop | **large files** (memory friendly) |

Simpler alternatives: `f.read().splitlines()` gives lines without `\n`.

## Part 3: Writing and appending

```python
# --- 3A: "w" overwrites ---
with open("log.txt", "w", encoding="utf-8") as f:
    f.write("start\n")
with open("log.txt", "w", encoding="utf-8") as f:
    f.write("second run\n")                 # "start" is GONE

# --- 3B: "a" appends ---
for i in range(3):
    with open("log.txt", "a", encoding="utf-8") as f:
        f.write(f"entry {i}\n")
print(open("log.txt", encoding="utf-8").read())

# --- 3C: writelines(): a list of strings (you add the \n yourself) ---
names = ["Ana", "Rafi", "Mim"]
with open("names.txt", "w", encoding="utf-8") as f:
    f.writelines(name + "\n" for name in names)

# --- 3D: print() can write to a file ---
with open("report.txt", "w", encoding="utf-8") as f:
    print("Report", file=f)
    print("-" * 20, file=f)                  # print adds the newline for you

# --- 3E: "x" refuses to overwrite ---
try:
    with open("report.txt", "x", encoding="utf-8") as f:
        f.write("new")
except FileExistsError:
    print("report.txt already exists, not overwritten")

# --- 3F: write only accepts strings ---
with open("nums.txt", "w", encoding="utf-8") as f:
    # f.write(42)               # TypeError: write() argument must be str
    f.write(str(42) + "\n")
    f.write(f"{3.14159:.2f}\n")
```

**Think first:** You want to add one line to the end of an existing file. Which mode is correct? What would happen with `"w"`? What about `"r+"` and writing right after opening?

## Part 4: Paths

**Concept:** A path says *where* a file is. A **relative** path (`data/notes.txt`) starts from the **current working directory**, which is where you ran Python, not necessarily where the script lives. An **absolute** path starts from the root (`C:\Users\...` or `/home/...`).

```python
import os
from pathlib import Path

# --- 4A: where am I? ---
print(os.getcwd())                          # current working directory
print(Path.cwd())                           # same, as a Path object
print(Path(__file__).resolve())             # this script's full path
print(Path(__file__).resolve().parent)      # the folder containing this script

# --- 4B: build paths with Path and the / operator (works on Windows AND Linux) ---
base = Path(__file__).resolve().parent
data_dir = base / "m09_data"
file_path = data_dir / "notes.txt"
print(file_path)

# Don't glue paths with strings: "m09_data" + "/" + "notes.txt" breaks on other systems

# --- 4C: parts of a path ---
p = Path("project/reports/summary.final.txt")
print(p.name)        # summary.final.txt
print(p.stem)        # summary.final
print(p.suffix)      # .txt
print(p.parent)      # project/reports
print(p.parts)       # ('project', 'reports', 'summary.final.txt')
print(p.with_suffix(".csv"))        # project/reports/summary.final.csv
print(p.with_name("other.txt"))

# --- 4D: checks ---
print(file_path.exists(), file_path.is_file(), data_dir.is_dir())

# --- 4E: create folders ---
data_dir.mkdir(parents=True, exist_ok=True)     # no error if it already exists

# --- 4F: Path shortcuts for small files ---
note = data_dir / "hello.txt"
note.write_text("Hello\nWorld\n", encoding="utf-8")     # overwrite
print(note.read_text(encoding="utf-8"))
print(note.stat().st_size, "bytes")

# --- 4G: list and search ---
for item in data_dir.iterdir():                 # everything directly inside
    print(item.name, "(dir)" if item.is_dir() else "(file)")
print(sorted(data_dir.glob("*.txt")))           # pattern match
print(list(base.rglob("*.py"))[:5])             # search in all subfolders

# --- 4H: rename, copy, delete ---
import shutil
note.rename(data_dir / "hello_renamed.txt")
shutil.copy(data_dir / "hello_renamed.txt", data_dir / "backup.txt")
(data_dir / "backup.txt").unlink()              # delete a file (permanent!)
# shutil.rmtree(folder)                         # delete a whole folder (very dangerous)
```

**Windows tip:** in a plain string, `"C:\new\test"` is broken because `\n` and `\t` are escape characters. Use `Path("C:/new/test")` or a raw string `r"C:\new\test"`.

**Think first:** You run `python m09/m09_files.py` from the folder above. Will `open("notes.txt")` look beside the script or in the folder you ran it from? Test it by running from two different folders.

## Part 5: Errors with files

```python
from pathlib import Path

def read_text_file(path):
    """Return the file's text, or None with a clear message on failure."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Not found: {path}")
    except IsADirectoryError:
        print(f"{path} is a folder, not a file")
    except PermissionError:
        print(f"No permission to read {path}")
    except UnicodeDecodeError:
        print(f"{path} is not valid UTF-8 text (maybe a binary file)")
    return None

print(read_text_file("missing.txt"))
print(read_text_file("."))
```

`OSError` is the parent of `FileNotFoundError`, `PermissionError`, and `IsADirectoryError`. Catch the specific ones when you can react differently to each. Catch `OSError` for a general "file problem" handler.

## Part 6: Binary files and copying

```python
# --- 6A: text vs bytes ---
data = "হ".encode("utf-8")
print(data, len(data))           # one Bangla character takes 3 bytes in UTF-8

# --- 6B: copy any file (image, PDF, ...) in chunks ---
def copy_file(src, dst, chunk_size=1024 * 1024):
    with open(src, "rb") as fin, open(dst, "wb") as fout:   # two files in one `with`
        while True:
            chunk = fin.read(chunk_size)
            if not chunk:                   # empty bytes means end of file
                break
            fout.write(chunk)

copy_file("poem.txt", "poem_copy.txt")
print(Path("poem.txt").stat().st_size == Path("poem_copy.txt").stat().st_size)
```

Use `"b"` for anything that isn't plain text. Don't pass `encoding` in binary mode.

## Part 7: CSV (a very common file type)

```python
import csv

# --- 7A: write a CSV ---
rows = [
    {"name": "Ana",  "dept": "CSE", "marks": 78},
    {"name": "Rafi", "dept": "EEE", "marks": 91},
]
with open("students.csv", "w", newline="", encoding="utf-8") as f:   # newline="" avoids blank rows on Windows
    writer = csv.DictWriter(f, fieldnames=["name", "dept", "marks"])
    writer.writeheader()
    writer.writerows(rows)

# --- 7B: read a CSV as dicts ---
with open("students.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print(row["name"], int(row["marks"]) + 5)    # every value is a STRING

# Don't split on "," yourself. CSV handles quotes and commas inside fields.
```

Everything read from a text file is a string, so convert numbers with `int()` or `float()`, and guard that with `try/except` (Module 8).

## Part 8: Working with an API

**Concept:** An **API** (Application Programming Interface) lets one program talk to another. A **web API** works over HTTP. Your program sends a **request** (URL, method, optional parameters) and gets back a **response**: a status code, headers, and a body that is usually JSON.

| Piece | Meaning | Example |
|---|---|---|
| URL / endpoint | what you ask for | `https://jsonplaceholder.typicode.com/users` |
| Method | the action | `GET` (read), `POST` (create), `PUT`/`PATCH` (update), `DELETE` |
| Query parameters | filters in the URL | `?userId=1&_limit=3` |
| Status code | result of the request | 200 OK, 404 not found, 429 too many requests, 500 server error |
| Body | the data | JSON text, which you parse with `json.loads` (Module 10) |

JSONPlaceholder is a free fake API made for practice, and it needs no account. These scripts need an internet connection.

```python
# m09_api.py
import json
import urllib.request
import urllib.parse
import urllib.error

BASE = "https://jsonplaceholder.typicode.com"

def get_json(path, params=None, timeout=10):
    """GET BASE+path and return parsed JSON, or raise a clear error."""
    url = BASE + path
    if params:
        url += "?" + urllib.parse.urlencode(params)      # builds a=1&b=2 safely
    request = urllib.request.Request(url, headers={"User-Agent": "py-learning/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            print("status:", response.status)
            body = response.read().decode("utf-8")
            return json.loads(body)
    except urllib.error.HTTPError as e:          # server answered with 4xx/5xx
        raise RuntimeError(f"Server error {e.code} for {url}") from e
    except urllib.error.URLError as e:           # no network, DNS failure, timeout
        raise RuntimeError(f"Network problem: {e.reason}") from e
    except json.JSONDecodeError as e:            # server returned non-JSON
        raise RuntimeError("Response was not valid JSON") from e

users = get_json("/users")
print(len(users), "users")
print(users[0]["name"], "|", users[0]["address"]["city"])   # nested JSON, Module 4 skills

posts = get_json("/posts", params={"userId": 1, "_limit": 3})
for p in posts:
    print(p["id"], p["title"][:40])

try:
    get_json("/doesnotexist/999")
except RuntimeError as e:
    print("Handled:", e)
```

The popular **`requests`** library is more convenient: install it with `pip install requests`.

```python
import requests

resp = requests.get("https://jsonplaceholder.typicode.com/users",
                    params={"_limit": 3}, timeout=10)
resp.raise_for_status()          # raises an exception for 4xx/5xx
users = resp.json()              # parse the JSON body for you
print([u["name"] for u in users])

# POST: send data to create something (this fake API pretends to save it)
new_post = requests.post("https://jsonplaceholder.typicode.com/posts",
                         json={"title": "Hi", "body": "Test", "userId": 1}, timeout=10)
print(new_post.status_code, new_post.json())
```

**API habits:**

- Always set a **timeout**. Without one, your program can hang forever.
- Always handle **network and HTTP errors**, because servers fail.
- Check the **status code** before trusting the body.
- **Never hard-code secret keys.** Use environment variables (`os.environ.get("API_KEY")`), and keep them out of Git.
- Respect rate limits, and don't call an API in a tight loop.
- **Cache** results in a file so you don't re-fetch the same data (Case 8).

## Part 9: Case studies

### Case 1: Append-only logger

```python
from datetime import datetime
from pathlib import Path

LOG = Path("m09_data/app.log")
LOG.parent.mkdir(parents=True, exist_ok=True)

def log(level, message):
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with LOG.open("a", encoding="utf-8") as f:
        f.write(f"{stamp} [{level}] {message}\n")

log("INFO", "app started")
log("ERROR", "disk almost full")
log("INFO", "app stopped")

def count_levels(path):
    counts = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) >= 3 and parts [git-scm](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup).startswith("["):
                level = parts [git-scm](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup).strip("[]")
                counts[level] = counts.get(level, 0) + 1
    return counts

print(count_levels(LOG))
```

### Case 2: Word statistics for any text file

```python
import string

def file_stats(path, top=5):
    freq, lines, chars = {}, 0, 0
    with open(path, encoding="utf-8") as f:
        for line in f:                          # memory-safe: one line at a time
            lines += 1
            chars += len(line)
            cleaned = line.lower().translate(str.maketrans("", "", string.punctuation))
            for word in cleaned.split():
                freq[word] = freq.get(word, 0) + 1
    ranked = sorted(freq.items(), key=lambda kv: kv [docs.github](https://docs.github.com/enterprise/11.10.340/user/articles/adding-an-existing-project-to-github-using-the-command-line), reverse=True)
    return {"lines": lines, "chars": chars, "words": sum(freq.values()),
            "unique": len(freq), "top": ranked[:top]}

print(file_stats("poem.txt"))
```

### Case 3: Search across files (a mini `grep`)

```python
from pathlib import Path

def search_files(folder, keyword, pattern="*.py"):
    keyword = keyword.lower()
    hits = []
    for path in Path(folder).rglob(pattern):
        try:
            with path.open(encoding="utf-8") as f:
                for number, line in enumerate(f, start=1):
                    if keyword in line.lower():
                        hits.append((str(path), number, line.strip()))
        except (UnicodeDecodeError, PermissionError):
            continue                            # skip unreadable files, keep going
    return hits

for file, number, text in search_files(".", "def ")[:10]:
    print(f"{file}:{number}: {text}")
```

### Case 4: File organizer by extension

```python
import shutil
from pathlib import Path

CATEGORIES = {".jpg": "images", ".png": "images", ".pdf": "documents",
              ".txt": "documents", ".py": "code", ".csv": "data"}

def organize(folder, dry_run=True):
    """Move files into subfolders by type. dry_run=True only PRINTS what would happen."""
    folder = Path(folder)
    moved = 0
    for item in folder.iterdir():
        if not item.is_file():
            continue
        target_dir = folder / CATEGORIES.get(item.suffix.lower(), "other")
        target = target_dir / item.name
        if dry_run:
            print(f"would move {item.name} -> {target_dir.name}/")
        else:
            target_dir.mkdir(exist_ok=True)
            if target.exists():
                print("skip (already exists):", item.name)
                continue
            shutil.move(str(item), str(target))
        moved += 1
    return moved

organize("m09_data", dry_run=True)       # ALWAYS preview before touching real files
```

The `dry_run` pattern is a good habit for any program that moves or deletes files.

### Case 5: CSV report with calculated columns

```python
import csv
from pathlib import Path

def build_report(src, dst):
    rows = []
    with open(src, newline="", encoding="utf-8") as f:
        for line_no, row in enumerate(csv.DictReader(f), start=2):
            try:
                marks = float(row["marks"])
            except (KeyError, ValueError):
                print(f"line {line_no}: bad marks, skipped")
                continue
            row["grade"] = "A" if marks >= 80 else "B" if marks >= 60 else "C"
            rows.append(row)
    if not rows:
        return 0
    with open(dst, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)

print(build_report("students.csv", "report.csv"))
```

### Case 6: Key-value notes app persisting to a text file

```python
from pathlib import Path

NOTES = Path("m09_data/notes.txt")

def load_notes():
    if not NOTES.exists():
        return {}
    notes = {}
    for line in NOTES.read_text(encoding="utf-8").splitlines():
        if "=" in line:
            key, value = line.split("=", 1)       # split only once: values may contain "="
            notes[key.strip()] = value.strip()
    return notes

def save_notes(notes):
    NOTES.parent.mkdir(parents=True, exist_ok=True)
    text = "\n".join(f"{k}={v}" for k, v in notes.items())
    NOTES.write_text(text + "\n", encoding="utf-8")

notes = load_notes()
notes["wifi"] = "home=1234"
save_notes(notes)
print(load_notes())
```

This shows why JSON (Module 10) is better than inventing your own format. Values containing newlines would break this one.

### Case 7: Safe save (don't lose data on a crash)

```python
from pathlib import Path

def safe_write(path, text):
    """Write to a temp file first, then replace, so a crash mid-write can't corrupt the original."""
    p = Path(path)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(p)

safe_write("m09_data/important.txt", "precious data\n")
```

### Case 8: API with a file cache

```python
import json
import time
from pathlib import Path

CACHE_DIR = Path("m09_data/cache")
CACHE_DIR.mkdir(parents=True, exist_ok=True)

def cached_get(path, max_age_seconds=3600):
    """Return API data from the cache if fresh, otherwise fetch and save it."""
    cache_file = CACHE_DIR / (path.strip("/").replace("/", "_") + ".json")
    if cache_file.exists():
        age = time.time() - cache_file.stat().st_mtime
        if age < max_age_seconds:
            print("(cache hit)")
            return json.loads(cache_file.read_text(encoding="utf-8"))
    print("(fetching)")
    data = get_json(path)                         # from Part 8
    cache_file.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return data

users = cached_get("/users")            # fetches
users = cached_get("/users")            # cache hit: no network used
```

### Case 9: Downloading and saving API data as a report

```python
def user_report(limit=5):
    users = get_json("/users")[:limit]
    lines = ["NAME".ljust(25) + "CITY".ljust(15) + "COMPANY"]
    lines.append("-" * 60)
    for u in users:
        city = (u.get("address") or {}).get("city", "?")      # safe access, Module 4
        company = (u.get("company") or {}).get("name", "?")
        lines.append(u["name"].ljust(25) + city.ljust(15) + company)
    text = "\n".join(lines) + "\n"
    safe_write("m09_data/user_report.txt", text)
    return text

print(user_report())
```

### Case 10: Combine everything: a resilient "fetch, process, store" pipeline

```python
import json
from pathlib import Path

OUT = Path("m09_data/posts_by_user.json")

def build_posts_summary():
    try:
        posts = get_json("/posts")
    except RuntimeError as e:
        print("Could not fetch posts:", e)
        if OUT.exists():
            print("Using previously saved summary instead")
            return json.loads(OUT.read_text(encoding="utf-8"))
        return {}
    summary = {}
    for p in posts:
        summary[p["userId"]] = summary.get(p["userId"], 0) + 1
    safe_write(OUT, json.dumps(summary, indent=2))
    return summary

print(build_posts_summary())
```

When the network fails, this program uses old data instead of crashing. That kind of fallback separates scripts from software.

## Thinking toolkit

1. **Name the direction.** Are you reading, replacing, or adding? Choose the mode from that: `r`, `w`, or `a`.
2. **Ask "what if it isn't there?"** A missing file, empty file, or unavailable server is normal, so plan for it.
3. **Treat everything read as a string** until you convert it.
4. **Prefer `with` and `pathlib`.** They handle closing and OS differences for you.
5. **Process big files line by line.** Don't load a 2 GB log with `read()`.
6. **Preview destructive actions.** Use a dry run before moving or deleting.
7. **Separate fetching from processing.** Then you can test the processing on saved sample data without the network.
8. **Never trust external data.** Files and APIs can return missing keys, `null`, or the wrong type (Module 4 and Module 8 skills).
9. **Keep secrets out of code and Git.**

## Common mistakes

- Using `"w"` when you meant `"a"`, which wipes the file.
- Forgetting `\n` with `write()`, so everything lands on one line.
- Forgetting the file pointer is at the end, so a second `read()` returns `''`.
- Relying on the working directory, then getting `FileNotFoundError` when you run from another folder. Build paths from `Path(__file__).parent`.
- Gluing path strings by hand (`"data" + "/" + name`).
- Not closing files (use `with`).
- Missing `encoding="utf-8"`, which garbles Bangla text on some systems.
- Missing `newline=""` when using the `csv` module on Windows, which adds blank rows.
- Doing math on strings read from a file (`"10" + "5"` gives `"105"`).
- Reading a whole huge file into memory.
- Calling an API with no timeout and no error handling.
- Committing API keys or generated data to GitHub.
- Deleting files in a loop without a preview step.

## Mini tasks (`task09.py`)

1. **Mode lab:** Write a file with `"w"`, add to it with `"a"`, read it with `"r"`. Then re-open it with `"w"` and show that the earlier content vanished. Finally use `"x"` and catch the `FileExistsError`.
2. **Line numberer:** Read any text file and write a new file with each non-empty line numbered (`1: ...`). Skip blank lines but keep the original numbering for the remaining lines.
3. **Path explorer:** Print the current working directory, the script's folder, and for each file in that folder: name, suffix, and size in KB. Run the script from two different folders and compare.
4. **Safe reader:** Write `read_lines(path)` returning a list of stripped lines. It must return `[]` and print a helpful message for a missing file, a directory, and a non-UTF-8 file.
5. **Expense tracker:** Add expenses (`date, category, amount`) to `expenses.csv` through a menu. Show the total per category. Handle a non-numeric amount without crashing, and create the file with a header on the first run.
6. **Duplicate finder:** Walk through a folder with `rglob("*")` and report files with the same name and size. Use a dict keyed by `(name, size)`.
7. **File splitter and merger:** Split a text file into chunks of N lines (`part_1.txt`, `part_2.txt`, ...) and write a function that merges them back. Check that the merged file equals the original.
8. **API explorer:** Using JSONPlaceholder, print each user's name with the number of posts they wrote. Fetch `/users` and `/posts` once each, then use a dict to count. Wrap everything in error handling.
9. **Cached API:** Extend Case 8 so the cache stores the fetch time inside the JSON, and add `force_refresh=False`.
10. **Bonus, backup tool:** Copy every `.py` file from your project folder into `backup/<today's date>/`, skipping files that are unchanged (compare modified time and size). Print a summary of copied and skipped files.
11. **Bonus, think hard:** In Case 7, why write to a temp file and then replace? What exactly could go wrong if you call `write_text` directly on the real file and the power fails halfway?

## Git checkpoint

```bash
echo "m09_data/" >> .gitignore
echo "*.log" >> .gitignore
git add .
git commit -m "Add module 9: file I/O and APIs"
git push
```

Generated data, logs, caches, and API keys don't belong in the repo. Add them to `.gitignore` before your first commit of them.

Say **next** for Module 11 (OOP I: why classes, `__init__`, `self`). If any traceback or API response confuses you, paste it here and we'll read it together.
