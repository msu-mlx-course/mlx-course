---


title: Install guide
nav_order: 4
---
{% comment %}

# Install guide (Week 1)
{: .no_toc }

Plan on 30 to 45 minutes and a stable internet connection; you will download about 400 MB in total. If you get stuck, stop, take a screenshot of the error, and bring it to Thursday's studio. **A stuck attempt with a screenshot counts as full prep.**

1. TOC
{:toc}

## Before you start

**Check your Mac (2 min).** Click the Apple menu > **About This Mac** and confirm:

- **Chip** says Apple M1, M2, M3, M4, or M5 (any version: Pro, Max, Air)
- **macOS** is 14 (Sonoma) or later
- You know your Mac's login password (the installer asks for it)

If your Mac says **Intel**, or you are on Windows or a Chromebook, do not install anything. Fill in the hardware form and you will get a loaner or lab Mac. You are not behind.

**Words you will meet.**

| Word | What it means here |
|---|---|
| Terminal | An app where you type commands instead of clicking. |
| Command | One line you type in Terminal, then press Return. |
| Python | The programming language our labs use. |
| Virtual environment | A private folder of tools for this course, so nothing else on your Mac is affected. |
| pip | Python's installer for add-on packages. |
| MLX, mlx-lm | Apple's machine learning tools, and the add-on that runs language models. |
| Model | The trained file that produces text. Ours is small (about 278 MB). |

Type each line in the grey boxes exactly, then press **Return**. You can copy and paste them from this page.

## Step 1: Install Python 3.15 (10 min)

Your Mac has an older Python built in, which is too old for MLX. You will install a newer one alongside it.

1. Go to **python.org/downloads/macos** and download the latest **Python 3.15** "macOS 64-bit universal2 installer." (3.12 also works. Skip any "free-threaded" option.)
2. Open the downloaded `.pkg` file and click through the installer with the default choices. Enter your Mac password when asked.
3. When it finishes, a Finder window opens. Double-click **Install Certificates.command**. A Terminal window shows some text and says it is done; close it.
4. Open **Terminal**: press Command + Space, type `Terminal`, press Return.
5. Check the install:

```
python3.15 --version
```

You should see `Python 3.15.` followed by a number.

{: .note }
Type `python3.15`, not just `python3`. On some Macs plain `python3` opens a pop-up asking to install "command line developer tools." If that happens, click **Cancel**; you do not need it this week.

## Step 2: Make your course environment (5 min)

This creates a private folder of tools just for this course, plus a folder for your work.

```
python3.15 -m venv ~/mlx-course
mkdir -p ~/mlx-course-work
source ~/mlx-course/bin/activate
```

The start of your Terminal line should now show **(mlx-course)**. That means the environment is on. While it is on, you can type `python` instead of `python3.15`.

## Step 3: Install the course packages (5 to 10 min)

With **(mlx-course)** showing, run:

```
python -m pip install --upgrade pip
python -m pip install mlx-lm jupyterlab
```

It is finished when you see `Successfully installed` and your prompt returns. Yellow "WARNING" lines are usually fine; red "ERROR" lines are not (see the last section).

Quick check:

```
python -c "import mlx.core as mx; print(mx.__version__)"
```

A version number means MLX is installed.

## Step 4: Run the setup check (5 min)

1. Download [check_setup.py](files/check_setup.py) (right-click > Save Link As). It lands in your Downloads folder.
2. Move it into your work folder and run it:

```
mv ~/Downloads/check_setup.py ~/mlx-course-work/
cd ~/mlx-course-work
python check_setup.py
```

The first run downloads the model (about 278 MB), so lines 1 to 6 appear quickly and line 7 may take a few minutes. A working setup looks like this (your version numbers may differ):

```
1. Python: 3.15.x
2. Machine: arm64
3. macOS: 14.x or higher
4. MLX: 0.x
5. Device: Device(gpu, 0)
6. Array test: 12
7. Model says: (one sentence defining intelligence)
```

3. Take a screenshot of the whole output (Command + Shift + 4, then drag over the window). You will submit it.
4. Copy line 7 into your notes exactly as written. You will use it in your reflection.

## Step 5: Open JupyterLab (2 min)

```
jupyter lab
```

Your browser opens a page showing your **mlx-course-work** folder. That is where our labs will run. To stop JupyterLab, go back to Terminal and press **Control + C** twice.

## Step 6: Every time you start work

You only install once. Each time you open a new Terminal window for class, run:

```
source ~/mlx-course/bin/activate
cd ~/mlx-course-work
jupyter lab
```

If **(mlx-course)** is not showing at the start of the line, the course tools are not on. Run the first line again.

## If something goes wrong

Find the message you see in the left column. If nothing matches, screenshot it and bring it to studio.

| What you see | What to do |
|---|---|
| `command not found: python3.15` | Python did not install. Rerun Step 1, then close and reopen Terminal. |
| Pop-up about "command line developer tools" | Click Cancel. Use `python3.15`, not `python3`. |
| `No matching distribution found for mlx` | The environment was made with the old Python (same fix if line 1 of the check shows 3.9). Run `rm -rf ~/mlx-course`, then redo Steps 2 and 3. |
| `ModuleNotFoundError: No module named 'mlx'` | The environment is off. Run `source ~/mlx-course/bin/activate`, then try again. |
| Line 2 says `x86_64` | Terminal is running in Intel mode. In Finder > Applications > Utilities, right-click Terminal > Get Info, uncheck "Open using Rosetta," reopen Terminal, redo Steps 2 to 4. |
| Line 3 shows macOS 13 or lower | Update macOS in System Settings > General > Software Update, or request a loaner. |
| Line 7 stalls or shows a network or SSL error | Check your Wi-Fi, run Install Certificates.command from Step 1, then rerun. Slow internet: finish on campus Wi-Fi. |
| Line 7 is very slow | Close other apps and browser tabs, then rerun. |

Need help before Thursday? Post your screenshot in the course discussion board under "Setup help."

{% endcomment %}
