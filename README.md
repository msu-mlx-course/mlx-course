# Understanding, Building, and Teaching AI on Apple Silicon

A 14-week course, from concepts, to MLX, to the classroom. Michigan State University, Spring 2027 (Tue/Thu, January 19 to April 29).

**Course website:** https://OWNER.github.io/REPO/ (published from the `docs/` folder)

## What is in this repo

| Folder | Contents | Published to website? |
|---|---|---|
| `docs/` | Course website: home, syllabus, schedule, install guide, week pages, resources | Yes |
| `docs/files/` | Student downloads (`check_setup.py`, `tokenizer_probe.py`, `requirements.txt`) | Yes |
| `materials/week-NN/` | Slides and handouts for each week | No |
| `instructor/` | Session plans, answer keys, rubrics | No |

Anything inside `docs/` is public on the website, even though the repo is private. Keep answer keys and instructor notes out of `docs/`.

## Adding materials each week

1. Put decks in `materials/week-NN/slides/` and handouts in `materials/week-NN/handouts/`.
2. To share a file on the website, also save a PDF export to `docs/files/` and link it from `docs/weeks/week-NN.md`.
3. Commit and push. The site rebuilds automatically within a few minutes.

You can do all of this in the browser on github.com (Add file > Upload files), or with GitHub Desktop.

## Student environment

Apple silicon Mac, macOS 14+, Python 3.10+. See `docs/setup.md` or the Install guide on the website.

```
python3.13 -m venv ~/mlx-course
source ~/mlx-course/bin/activate
python -m pip install -r requirements.txt
```

## License

Course materials: [CC BY-NC-SA 4.0](LICENSE.md). Code: [MIT](LICENSE-CODE).
