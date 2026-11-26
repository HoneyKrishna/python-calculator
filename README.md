# Python Calculator Project

Two versions included so you can learn progressively.

## 1. `calculator.py` — Console version

A menu-driven calculator that runs in the terminal.

**Features**
- Add, subtract, multiply, divide, power, modulus, square root
- Input validation (rejects non-numeric input instead of crashing)
- Handles divide-by-zero and negative-square-root errors gracefully
- Keeps a history of calculations you can view mid-session

**Run it:**
```bash
python calculator.py
```

No installs needed — uses only Python's built-in `math` module.

## 2. `calculator_gui.py` — Graphical version

A windowed calculator built with Tkinter (included with standard Python).

**Run it:**
```bash
python calculator_gui.py
```

If `tkinter` isn't found (rare, mostly on minimal Linux installs), install it with:
- Ubuntu/Debian: `sudo apt-get install python3-tk`
- Fedora: `sudo dnf install python3-tkinter`
- Windows/Mac: comes with the standard Python installer already.

## How the code is organized

- Each operation (`add`, `subtract`, etc.) is its own function — easy to test and reuse.
- The console version stores operations in a dictionary (`OPERATIONS`) mapping menu keys to functions — this avoids a long chain of if/elif statements and makes it easy to add new operations.
- The GUI version keeps the expression as a string and evaluates it safely by only allowing digits and operators through before calling `eval()`.

## Ideas to extend this project (good next steps)

1. **Add more operations**: factorial, trigonometric functions (`sin`, `cos`), logarithms.
2. **Add unit tests**: use Python's built-in `unittest` to test each function (e.g. assert `divide(10, 2) == 5`, assert `divide(1, 0)` raises an error).
3. **Save history to a file**: write each calculation to a `history.txt` so it persists between runs.
4. **Keyboard support in the GUI**: bind number/operator keys so users can type instead of clicking.
5. **Scientific mode**: add a toggle for advanced functions in the GUI.
6. **Package it**: turn it into an installable command-line tool using `setuptools` or distribute the GUI as a `.exe`/`.app` with `pyinstaller`.

## Learning checklist

If you're using this project to learn, make sure you understand:
- [ ] Why each operation is a separate function
- [ ] How `try/except` prevents the program from crashing on bad input
- [ ] How the dictionary-based menu (`OPERATIONS`) avoids repetitive code
- [ ] How Tkinter's `grid()` layout positions buttons
- [ ] Why `eval()` is used carefully (only after filtering allowed characters) — using it on raw, unchecked input is a security risk
