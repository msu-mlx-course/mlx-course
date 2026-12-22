---
title: "Using JupyterLab"
nav_order: 5   # change to place it where you want in the sidebar
---

# Using JupyterLab
{: .no_toc }

JupyterLab is where you will do most of the hands-on work in this course. It opens in your web browser, but it runs on your own Mac. A **notebook** (a file ending in `.ipynb`) mixes text you read and write with code you run, one small piece at a time.

1. TOC
{:toc}

---

## Install JupyterLab (once)

If you finished the [install guide]({{ '/setup.html' | relative_url }}){:target="_blank"}, JupyterLab is already installed. Skip to the next section.

If not, open **Terminal** (Command + Space, type `Terminal`, press Return) and run:

```
source ~/mlx-course/bin/activate
python -m pip install jupyterlab
```

Check that it worked:

```
jupyter lab --version
```

A version number means you are ready. If you see `No such file or directory` after the first line, you have not made your course environment yet; do the [install guide]({{ '/setup.html' | relative_url }}){:target="_blank"} first.

---

## Start JupyterLab (every time)

Open Terminal and run these three lines:

```
source ~/mlx-course/bin/activate
cd ~/mlx-course-work
jupyter lab
```

- Your Terminal line should start with **(mlx-course)** after the first line. That means the course tools are on.
- After the third line, your web browser opens a JupyterLab tab. The file list on the left shows your **mlx-course-work** folder.
- **Leave the Terminal window open** while you work. Closing it stops JupyterLab.

---

## Get a notebook from the course site

Each lab notebook is posted on this site. The easiest way to get one into your work folder is from Terminal.

1. Open a **new** Terminal window (Command + N), since the first one is busy running JupyterLab.
2. Run these two lines, replacing the address with the notebook's link from the week page:

```
cd ~/mlx-course-work
curl -O https://msu-mlx-course.github.io/mlx-course/files/NOTEBOOK_NAME.ipynb
```

3. Back in JupyterLab, the notebook appears in the file list on the left. If it does not, click the refresh button (circular arrow) at the top of the file list.

**Prefer your browser?** In Safari, Control-click (or right-click) the notebook link and choose **Download Linked File**. Then drag the file from your Downloads folder into your **mlx-course-work** folder. If the downloaded name ends in `.ipynb.txt`, rename it to end in `.ipynb`. Do not just click the link: the browser shows the notebook as a page of code instead of saving it.

---

## Open and work in a notebook

**Open it.** Double-click the notebook in the file list on the left. If JupyterLab asks you to choose a kernel, pick **Python 3 (ipykernel)**. (The kernel is the part that runs your code.)

**Cells.** A notebook is a stack of boxes called cells.

| Cell type | What it looks like | What you do |
| --- | --- | --- |
| Code cell | Grey box, with `[ ]:` on the left | Click in it and press **Shift + Return** to run it. Output appears underneath. |
| Text cell | Plain formatted text | Double-click to edit it. Press **Shift + Return** to show it formatted again. |

**Is it running?** While a code cell runs, its label shows `[*]`. When it finishes, the star becomes a number, such as `[3]`. Wait for the number before running the next cell.

**Run cells in order, top to bottom.** Later cells often use something an earlier cell set up. If you see an error such as `NameError: name 'tokenizer' is not defined`, an earlier cell has not been run. To run everything in order, use **Run > Run All Cells**.

**Start fresh.** If things get confusing, use **Kernel > Restart Kernel and Run All Cells**. This clears the memory and runs the whole notebook again from the top.

---

## Save and submit

**Save often:** press **Command + S** or choose **File > Save Notebook**. JupyterLab also saves every few minutes, but do not rely on it.

**To submit a notebook:**

1. Make sure every code cell has output and every answer cell is filled in.
2. Save (Command + S).
3. Choose **File > Download**. The notebook goes to your Downloads folder.
4. Upload that `.ipynb` file to the assignment on D2L.

Your working copy also stays in your **mlx-course-work** folder. To find it in Finder: **Go > Home**, then open **mlx-course-work**.

---

## Stop JupyterLab

1. Save your notebook.
2. Choose **File > Shut Down** in JupyterLab, or go to the Terminal window running JupyterLab and press **Control + C** twice.
3. You can now close the browser tab and the Terminal window.

---

## If something goes wrong

| What you see | What to do |
| --- | --- |
| `command not found: jupyter` | The course tools are off. Run `source ~/mlx-course/bin/activate`, then `jupyter lab` again. |
| The browser does not open | In Terminal, find the line starting with `http://localhost:8888/lab?token=` and copy the whole address into your browser. |
| `ModuleNotFoundError: No module named 'mlx'` inside the notebook | JupyterLab was started without the course tools on. Stop it (Control + C twice), run the three start-up lines again, and reopen the notebook. |
| The notebook is not in the file list | Click the refresh button at the top of the file list. Check that you downloaded it into `~/mlx-course-work`. |
| A cell shows `[*]` for a very long time | Loading a model the first time can take a few minutes. If it is still running after 10 minutes, use **Kernel > Interrupt Kernel**, close other apps, and try again. |
| "Kernel died" or "Kernel restarting" message | Your Mac ran short of memory. Close other apps and browser tabs, then **Kernel > Restart Kernel** and run the cells from the top. |
| You closed Terminal by accident | JupyterLab stopped. Save is not possible until you restart it; any unsaved changes since the last save may be lost. Run the three start-up lines again. |

Still stuck? Take a screenshot and post it on the course discussion board, or bring it to studio.
