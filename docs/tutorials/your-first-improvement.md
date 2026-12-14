# Get the paragraph back

We're going to lose a paragraph, pass a test that says everything's fine, and give an agent a better way to tell when
it's finished.

You'll need Python 3, a terminal and a few minutes with your usual coding agent. No Hillclimb installation. Work in a
new, empty directory. Use `python3` below, or the name of your Python 3 executable.

## 1. Try the app

Save this as `notes.py`. We've spared no expense on the interface.

```python
import sys
from pathlib import Path

draft = ""

if sys.argv[1] == "save":
	draft = sys.stdin.read()
	Path("draft.txt").write_text(draft, encoding="utf-8")
	print("Saved.")
elif sys.argv[1] == "open":
	print(draft, end="")
```

Run `python3 notes.py save`. Type a line of your wedding speech, press Enter, then signal end of input with Ctrl+D
(Ctrl+Z followed by Enter on Windows). You'll see `Saved.`

Now run:

```sh
python3 notes.py open
```

Nothing. Open `draft.txt` in your editor. There's the speech.

You've established a **baseline**: saving writes the words to disk, but opening the app in a new process shows none of
them. Nobody had to go offline for this one. Our magnificent application has never been online.

## 2. Try a passing test

Save the following as `check.py` next to `notes.py`, then run `python3 check.py`.

```python
import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

app = Path(__file__).with_name("notes.py").resolve()
os.environ["PYTHONIOENCODING"] = "utf-8"
speech = "Dear Zoë,\n\nI promised to keep this short.\n"


def save_speech(desk):
	subprocess.run(
		[sys.executable, app, "save"],
		cwd=desk,
		input=speech,
		stdout=subprocess.DEVNULL,
		encoding="utf-8",
		check=True,
	)
	assert (Path(desk) / "draft.txt").read_text(encoding="utf-8") == speech
	print("The file contains the speech.")


with TemporaryDirectory() as desk:
	save_speech(desk)
```

The test passes. Would you trust the app with your speech?

We'd keep that check for now. It tells us something useful about where the fault might be. We still need to go through
the front door.

## 3. Make the check fail for the right reason

Replace the last two lines of `check.py` (the `with` block) with this:

```python
with TemporaryDirectory() as desk:
	save_speech(desk)
	reopened = subprocess.run(
		[sys.executable, app, "open"],
		cwd=desk,
		capture_output=True,
		encoding="utf-8",
		check=True,
	)
	assert reopened.stdout == speech, repr(reopened.stdout)
	print("The app opens with the exact speech.")
```

Run `python3 check.py` again. The first check still passes. The second reports `AssertionError: ''`. Those two little
quotes are the empty page you saw.

The temporary directory gives each run its own notebook. The two processes share the directory but can't share a
variable. We've made the part that hurts happen on demand.

## 4. Hand over one issue

Give your agent the directory and this request:

> After saving a note, opening it in a fresh process displays nothing. Make the exact text survive a restart, including
> accents, blank lines and the final newline. Opening a brand-new notebook should still show an empty page. Reproduce
> the failure with `python3 check.py`, fix the app and run it again. Leave my checks intact. Show me what you changed
> and how you checked the new-notebook case.

You could easily fix this one yourself. The exercise is to give somebody else a way to know when to stop. Notice how
little we had to tell them about Python.

## 5. Try to prove the agent wrong

Run the check yourself. Expect both messages. Then run `python3 notes.py open` in your original directory. You should
get **your** line back, not our promise to Zoë.

Try a second draft with a different ending. Save it, reopen it and look for the old ending. In another empty directory,
try opening a fresh copy of the app before saving anything. If it throws an exception, the issue is still open.

Once you're satisfied, keep the repeatable check with the app. Add the fresh-notebook case if the agent hasn't already.
The next contributor should be able to discover a regression without borrowing your speech.

You've practiced Hillclimb: observe a gap, establish a way to detect it, try a change and keep the improvement as the
new baseline.

[Try two devices next](your-first-batch.md) · [Write an issue for your own project](../how-to/write-an-issue.md)
