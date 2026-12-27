---
title: "Day 2 (Thu 2/4)"
parent: "Week 3: What Is (and Isn't) AI?"
grand_parent: Weeks
nav_order: 2
published: false   # change to true to release
---

# Week 3, Day 2: Studio lab
Thu 2/4 · [Week 3 overview](./)

A teacher wants an app that sorts students' leaf photos into four kinds of trees. Would you give a first version to a fifth-grade class? Today you test the model behind it, decide when the app should say "not sure," and work out which Apple tools you would need for a project of your own.

## Before class

Plan on about 45 minutes.

1. **Watch** two short segments (10 min). Write down one piece of advice about choosing a framework.
   - Apple, [Machine Learning & AI Group Lab](https://developer.apple.com/videos/play/wwdc2026/8121/), 4:13 to 8:11
   - Apple, [Meet Core AI](https://developer.apple.com/videos/play/wwdc2026/324), 0:00 to 4:57
2. **Draft five glossary entries** (25 min): label, feature, parameter (weight), inference, and confidence score. For each one, write what it means, one school example, and one sentence on what it is *not*.
3. **Take one photo** (5 min) of something a fifth grader might show a leaf-sorting app by mistake. No people in the photo. Any phone photo is fine.
4. **Get the photo onto your Mac** (5 min). From an iPhone, use AirDrop, and look for it in your **Downloads** folder. From another phone, email it to yourself and save it.
5. **Bring** your Mac, your charger, and your glossary entries.

## In class

- Test the leaf sorter on ordinary photos, problem photos, and your own
- Decide how sure the model must be before the app gives an answer
- Match requests from teachers to Apple's frameworks
- Start a concept map for a tool you might build

### Get today's notebook

1. Open Terminal and run these two lines:

   ```
   cd ~/mlx-course-work
   curl -O https://msu-mlx-course.github.io/mlx-course/files/week03_day2.ipynb
   ```

2. Start JupyterLab:

   ```
   source ~/mlx-course/bin/activate
   jupyter lab
   ```

3. In the file list on the left, double-click `week03_day2.ipynb`.

You do not need to download the leaf photos or the model. The notebook gets them for you and shows you where to put your own photo. For help, see [Using JupyterLab]({{ '/jupyterlab.html' | relative_url }}).

## Due

- **Today, before you leave:** upload `week03_day2.ipynb` to D2L. Each partner submits a copy.
- **Tue 2/9: concept map.** Finish the map you start in class and upload it to D2L.

### Concept map

Make a one-page map that answers: *What would it take to build my tool for a school on Apple silicon, and what would I not need?* Include:

- your tool in the center, with the teacher or student who would use it
- all five frameworks (Create ML, Core ML, Core AI, MLX, and Foundation Models): connect the ones you would use, and say in a few words why you would not use the others
- at least eight ideas from this week, such as rule-based, deep learning, LLM, label, training, inference, on-device, cloud, or confidence score
- a short verb phrase on every arrow, so that box, arrow, box reads as a true sentence
- one arrow you are unsure about, marked with a question mark and a note saying why
- a caption of about 150 words, written to the teacher: what the tool would do, what student data it would touch, and one mistake to expect

Paper and a phone photo, slides, or a drawing tool are all fine. Neatness is not graded. The rubric is on D2L.
