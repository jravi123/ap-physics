# Contributing to the AP Physics 1 Repository

Welcome! This repository contains the AP Physics 1 book content—lessons, slides, quizzes, and diagrams—written mostly in Markdown (`.md`) files. If you have never used Git before, follow the steps below from start to finish.

## Before You Start (One-Time Setup)

1. **Create a GitHub account** at [github.com](https://github.com) (and ask the repo owner to add you as a collaborator if you will be pushing directly).
2. **Install Git** from [git-scm.com/downloads](https://git-scm.com/downloads).
3. **Tell Git who you are** — open your Terminal (Mac/Linux) or Git Bash (Windows) and run these two commands with your own name and GitHub email:
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "your.email@example.com"
   ```

---

## Step 1: Clone the Repository (Download a Local Copy)

**Cloning** downloads the entire project onto your computer so you can edit files locally.

In your terminal, move to a folder where you want the project to live (for example, `cd Desktop`), then run:

```bash
git clone https://github.com/jravi123/ap-physics.git
cd ap-physics
```

You are now inside the project folder!

> **Optional (Recommended):** To keep your edits separate from the main copy until they are reviewed, create your own branch before editing:
> ```bash
> git checkout -b my-update-name
> ```

---

## Step 2: Make Your Updates

Open the `ap-physics` folder in any text editor (like VS Code) and edit or add files:

* **Lesson pages:** `unit1_topic_*.md` through `unit8_topic_*.md` (Markdown with LaTeX math like `$v = v_0 + at$`, `>[!CALLOUT]` boxes, and diagrams)
* **Slides:** `slides/unit1_slides.md` – `slides/unit8_slides.md`
* **Revision & quizzes:** `revision.md`, `unit1_quiz.md`
* **Diagrams & images:** Generated into `images/` using `programs-for-gen/generate_diagrams.py`
* **Table of contents:** If you add a brand-new `.md` file, add a link to it in `SUMMARY.md` so it shows up in the book.

Save your files normally when you're done.

---

## Step 3: Add (Stage) Your Updates

First, check which files you changed:

```bash
git status
```

Modified or new files will show up in red. **Adding** (staging) tells Git which of those changes you want to include in your next save point.

* To add a specific file:
  ```bash
  git add unit1_topic_1.1_scalars_vectors.md
  ```
* Or to add **all** changed and new files at once:
  ```bash
  git add .
  ```

Run `git status` again—your files should now appear in green.

---

## Step 4: Commit Your Updates (Save a Snapshot)

A **commit** saves a permanent snapshot of your staged changes on your computer along with a short message describing what you did.

```bash
git commit -m "Fix typo and add example to Unit 1.1 scalars and vectors"
```

Keep the message inside the quotes short and clear so others know what changed.

---

## Step 5: Push Your Updates (Upload to GitHub)

**Pushing** uploads your saved commits from your computer to GitHub so everyone can see them.

* If you worked directly on `main`:
  ```bash
  git push origin main
  ```
* If you created a branch in Step 1 (e.g., `my-update-name`):
  ```bash
  git push -u origin my-update-name
  ```
  Then open [github.com/jravi123/ap-physics](https://github.com/jravi123/ap-physics) in your browser and click **Compare & pull request** to submit your changes for review.

> **First-time login note:** GitHub no longer accepts your regular password in the terminal. If prompted to sign in, either let the browser sign-in popup complete, use a [Personal Access Token](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens), or install the [GitHub CLI](https://cli.github.com/) and run `gh auth login` once.

---

## Quick Cheat Sheet for Next Time

Before starting new edits on another day, always grab the latest updates from GitHub first:

```bash
git pull origin main          # 1. Get the latest changes
# ... edit and save files ...
git status                    # 2. See what changed
git add .                     # 3. Stage your changes
git commit -m "Describe edit" # 4. Save a snapshot
git push origin main          # 5. Upload to GitHub
```
