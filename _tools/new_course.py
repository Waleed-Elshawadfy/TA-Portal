"""
new_course.py - create a course folder from _templates/course/.

    python _tools/new_course.py <semester-folder> <slug> "<Course title>" "<CODE>" <year 1-4|other> [major]

Examples
    python _tools/new_course.py 2026-2027/spring ece305-signals "Signals and Systems" "ECE 305" 3
    python _tools/new_course.py 2026-2027/spring mec220-sensors "Sensors" "MEC 220" 2 "Mechanical Eng."

The course appears on its semester page automatically.  Remember to point the
home-page listing at the semester you are currently teaching (index.qmd).
"""
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
from make_figures import cover  # noqa: E402

ORD = {"1": "1st", "2": "2nd", "3": "3rd", "4": "4th"}


def main(argv):
    if len(argv) not in (6, 7):
        sys.exit(__doc__)
    semester, slug, title, code, year = argv[1:6]
    major = argv[6] if len(argv) == 7 else "ECE"
    dest = ROOT / semester / slug
    if dest.exists():
        sys.exit(f"{dest} already exists")
    if not (ROOT / semester).is_dir():
        sys.exit(f"semester folder {semester} does not exist")
    shutil.copytree(ROOT / "_templates/course", dest)
    sem_label = Path(semester).name.capitalize()
    level = f"{ORD.get(year, year)}-year {major}"
    idx = dest / "index.qmd"
    text = idx.read_text(encoding="utf-8")
    text = text.replace('title: "Course name"', f'title: "{title}"', 1)
    text = text.replace('subtitle: "ECE 000, 3rd-year ECE"', f'subtitle: "{code}, {level}"', 1)
    text = text.replace("categories: [ECE, Year 3, Fall]",
                        f"categories: [{major}, Year {year}, {sem_label}]", 1)
    text = text.replace("**Level**\\\n3rd year, ECE", f"**Level**\\\n{level}", 1)
    text = text.replace('python _tools/make_figures.py cover "ECE 000"', f'python _tools/make_figures.py cover "{code}"')
    idx.write_text(text, encoding="utf-8")
    cover(dest, code, "sine")
    print(f"created {dest.relative_to(ROOT)}  -  edit its index.qmd next")


if __name__ == "__main__":
    main(sys.argv)
