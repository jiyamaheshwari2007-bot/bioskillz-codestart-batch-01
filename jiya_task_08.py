# ============================================================
#  BioSkillz CodeStart - Python Foundations | Batch 01
#  TASK 08: Git & GitHub (Session 08)
# ============================================================
#
#  Name            : Jiya Maheshwari
#  GitHub username : jiyamaheshwari2007-bot
#  Date            : 13 December 2026
#
#  Rename to: yourname_task_08.py before uploading.
#
#  NOTE: Items marked  >>> TODO <<<  must come from YOUR real
#  repo (link, file names, git log). Do them in the terminal
#  first, then paste the real results here.
# ============================================================

# ############################################################
#  PART A: SESSION EXERCISES
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Put the commands in order, then predict
# ------------------------------------------------------------
# Check what changed, stage it, save it locally, then upload.
ex1_order = "C, B, D, A"

# 1. After git init in a folder with 2 files, git status says:
#    "No commits yet" and lists both files under "Untracked files".
ex1_answer_1 = (
    "It says 'No commits yet' and lists both files under "
    "'Untracked files', because Git sees them but is not tracking them yet."
)

# 2. A commit only saves the change on your own computer.
ex1_answer_2 = (
    "No. A commit is saved only on my computer. "
    "The change reaches GitHub only after git push."
)

# 3. The dot means "the current folder".
ex1_answer_3 = (
    "The dot means the current folder, so git add . stages all new and "
    "changed files in this folder and its subfolders."
)


# ------------------------------------------------------------
# Exercise 2: What went wrong?
# ------------------------------------------------------------
ex2_error_1 = (
    "Why: Git does not know who I am, so it cannot put an author on the commit. "
    'Fix: git config --global user.name "Your Name"  and  '
    'git config --global user.email "you@example.com"'
)

ex2_error_2 = (
    "Why: there is no branch called main with a commit on it yet (nothing was "
    "committed, or my branch is still called master). "
    'Fix: git add .  then  git commit -m "Add files"  then  '
    "git branch -M main  then  git push -u origin main"
)

ex2_error_3 = (
    "Why: I am in a folder that is not a Git repository (I never ran git init, "
    "or I am in the wrong folder). "
    "Fix: cd into my project folder, or run git init here."
)

ex2_error_4 = (
    "Why: GitHub already has commits that I do not have on my computer "
    "(for example a README created on the website), so my push was rejected. "
    "Fix: git pull origin main  (then resolve conflicts if any)  and then git push"
)


# ------------------------------------------------------------
# Exercise 3: Build your repo
# ------------------------------------------------------------
# Commands: git init -> git add . -> git commit -m "..." ->
#           git remote add origin <URL> -> git branch -M main ->
#           git push -u origin main
repo_link = ""          # >>> TODO <<< e.g. "https://github.com/AdeelHussain20255/BioSkillz-CodeStart__Python-Foundations-Bootcamp"


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Push everything
# ------------------------------------------------------------
# >>> TODO <<< After pushing, copy the file names you SEE on your
# GitHub repo page, for example "ali_raza_task_01.py".
t1_files_in_repo = [
    # "yourname_task_01.py",
    # "yourname_task_02.py",
    # ... up to task_08
]


# ------------------------------------------------------------
# Task 2: README.md
# ------------------------------------------------------------
# Suggested README.md content (create it in your repo, then commit and push):
#
#   # BioSkillz CodeStart: Python Foundations
#
#   I am Adeel Hussain, a student in the BioSkillz CodeStart Python
#   Foundations bootcamp (Batch 01).
#
#   ## My tasks
#   - Task 01: ...
#   - Task 02: ...
#   - Task 07: NumPy and pandas
#   - Task 08: Git and GitHub
#
#   https://www.linkedin.com/in/adeel--dev/
#
# The FIRST line of the README is the title:
t2_readme_title = "# BioSkillz CodeStart: Python Foundations"


# ------------------------------------------------------------
# Task 3: Your history
# ------------------------------------------------------------
# >>> TODO <<< Make at least 3 commits with clear messages
# (e.g. "Add task 07", "Add README.md", "Add .gitignore"),
# then run  git log --oneline  and paste the REAL output here.
t3_git_log = """

"""


# ------------------------------------------------------------
# Task 4: .gitignore
# ------------------------------------------------------------
t4_gitignore = """
__pycache__/
.venv/
*.pyc
.DS_Store
"""


# ------------------------------------------------------------
# Task 5: Clone test
# ------------------------------------------------------------
# Replace <your-username> with your real GitHub username.
t5_commands = """
git clone https://github.com/AdeelHussain20255>/BioSkillz-CodeStart__Python-Foundations-Bootcamp.git
cd BioSkillz-CodeStart__Python-Foundations-Bootcamp
echo "Cloned and edited from a second folder." >> README.md
git add README.md
git commit -m "Update README from cloned copy"
git push
"""


# ------------------------------------------------------------
# Summary: run this file to check your answers are filled in
# ------------------------------------------------------------
answers = {
    "Exercise 1 order": ex1_order,
    "Repo link": repo_link,
    "README title": t2_readme_title,
    "Git log": t3_git_log.strip(),
    ".gitignore": t4_gitignore.strip(),
    "Clone commands": t5_commands.strip(),
}
for label, value in answers.items():
    status = "done" if value else "MISSING"
    print(f"{label:<18} {status}")
print("Task files listed:", len(t1_files_in_repo), "of 8")
