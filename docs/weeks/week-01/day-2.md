---
title: "Day 2 (Thu 1/21)"
parent: "Week 1: What Do We Mean by \"Intelligence\"?"
grand_parent: Weeks
nav_order: 2
---

# Week 1, Day 2: Studio lab
Thu 1/21 · [Week 1 overview](./)


1. TOC
{:toc}

# Week 1, Day 2: In-class activity
{: .no_toc }

Thursday, January 21 · Studio lab

Today you set up the tools we use all semester, then use them for the first time to ask a question from Tuesday: **whose intelligence counts?** You will work in a Jupyter notebook and submit it before you leave.

**Bring:** your Mac and charger, your Mac login password, and your exit ticket from Tuesday. No Apple silicon Mac? Tell the instructor at the start of class. You will get a loaner or a lab Mac.

**Work in pairs.** Where possible, pair one computing major with one education major. Take turns: one person types (driver), the other reads the steps aloud and watches for errors (navigator). Switch after each part. Each partner sets up their own Mac and submits their own notebook.


---

## Part 1: Set up your tools (40 min)

Follow the [install guide]({{ '/setup.html' | relative_url }}){:target="_blank"} on your own Mac, Steps 1 to 3. The short version is below. Type each line in Terminal and press Return.

**Step 1.** Download and install **Python 3.13** from [python.org/downloads/macos](https://www.python.org/downloads/macos/){:target="_blank"}. When it finishes, double-click **Install Certificates.command** in the Finder window that opens. Then open Terminal and check:

```
python3.13 --version
```

**Step 2.** Make your course environment and work folder:

```
python3.13 -m venv ~/mlx-course
mkdir -p ~/mlx-course-work
source ~/mlx-course/bin/activate
```

Your Terminal line should now start with **(mlx-course)**.

**Step 3.** Install the course packages:

```
python -m pip install --upgrade pip
python -m pip install mlx-lm jupyterlab
```

**Jargon log (both partners, while you wait).** Jot down every word you did not know or could not explain to a friend (for example: Terminal, virtual environment, pip, package). You will copy the list into your notebook in Part 3.

**Stuck?** Check the "If something goes wrong" table at the end of the [install guide]({{ '/setup.html' | relative_url }}){:target="_blank"}. Still stuck after 5 minutes? Raise your hand. Getting stuck is useful information for this course, not a failure.

---

## Part 2: Open the notebook and run the setup check (15 min)

**Step 1.** Download today's notebook into your work folder and open JupyterLab. In Terminal, with **(mlx-course)** showing:

```
cd ~/mlx-course-work
curl -O https://msu-mlx-course.github.io/mlx-course/files/week01_day2.ipynb
jupyter lab
```

Your browser opens JupyterLab. In the file list on the left, double-click **week01_day2.ipynb**.

**Step 2.** Fill in your names at the top. Then click in the first grey code cell and press **Shift + Return** to run it. The first run downloads a small language model (about 278 MB), so line 7 may take a few minutes. A working setup shows:

| Line | You should see |
| --- | --- |
| 1. Python | 3.10 or higher |
| 2. Machine | arm64 |
| 3. macOS | 14 or higher |
| 4. MLX | a version number |
| 5. Device | Device(gpu, 0) |
| 6. Array test | 12 |
| 7. Model says | one sentence |

**Step 3.** Copy line 7 into the **Your answer** cell below it, exactly as written. This is your model's answer to Tuesday's question: *define intelligence in one sentence.*

---

## Part 3: Tokenizer probe (25 min)

A language model does not read words. It reads **tokens**, small pieces of text. A sentence that splits into more tokens can cost more to process and may be handled less well. In this part you test whether the same sentence costs the same in every language.

Work through the Part 3 cells in your notebook:

1. Add the sentence "Every child deserves a good teacher." in two to four more languages: languages you, your partner, your families, or local K-12 students speak. Ask a native or heritage speaker in the room if you can. Run the cell.
2. Run the next cell, copy its output, and paste it into the first empty row of the [class token table](https://michiganstate-my.sharepoint.com/:x:/r/personal/ayadav_msu_edu/_layouts/15/Doc.aspx?sourcedoc=%7BACF05045-097A-4A3C-9DCA-4B3D52DA6F9C%7D&file=Week1_class_token_table.xlsx&action=default&mobileredirect=true&share=cQpFUPCsegk8Sp3KSz1S2m-cEgUDwJg9XVxflqJd9cmQ3j7o4A){:target="_blank"}. Add your information in column A, add names, leave column E alone.
3. Ask the model the intelligence question in another language. Does the definition change?
4. Answer the two questions in the notebook with your partner, and copy your jargon log into the table at the end.

{% comment %}
Instructor: replace the # in "class token table" with the link to the shared sheet before class.
{% endcomment %}

---

## Part 4: Class discussion (10 min)

1. Looking at the class token table, whose language does this model seem built around? What might that mean for a classroom that uses it?
2. Connect it to Tuesday: how is a model's "smartness" score like an IQ test score? How is it different?
3. What did today's setup assume about you: your computer, your English, your coding background, your time, your internet?

---

## Part 5: Submit your notebook before you leave (5 min)

- [ ] Every code cell has output, and every **Your answer** cell is filled in.
- [ ] Save: **File > Save Notebook** (or Command + S).
- [ ] Download: **File > Download**. You get `week01_day2.ipynb`.
- [ ] Upload that file to the **Week 1 Day 2 notebook** assignment on D2L.

Couldn't finish setup? Work in your partner's notebook on their Mac, then download a copy of it, put your own name at the top, and submit it. You will not lose points.

To stop JupyterLab afterward, go back to Terminal and press **Control + C** twice.

---

## After class

**Due before studio on Thursday, January 28:** a 400 to 600 word reflection, submitted on D2L.

**Reflection prompt.** Your model gave you a one-sentence definition of intelligence. Using that sentence, your token counts, and at least one reading from Tuesday (Cave or Gould), argue a position: *Whose intelligence does this tool appear to count, and how do you know?* End with one barrier you hit or saw during setup today, and who it would most likely affect in a K-12 or college classroom.

**Every time you start work from now on**, open Terminal and run:

```
source ~/mlx-course/bin/activate
cd ~/mlx-course-work
jupyter lab
```
