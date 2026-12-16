# Python Industry Practices Bootcamp

**MI4007 · Session 1 · 17 December 2026**

A student marked one task as complete and a different one changed. Can you reproduce the report even though the starter tests pass?

You’ll maintain a small command-line application, add tests and submit a pull request for review. Tasks live in memory. Quitting clears the list.

## 1. Make your own copy

You need a free GitHub account, Git, Python 3.10 or later and a text editor. The app and tests use only the Python standard library.

1. Open the [starter template](https://github.com/muthuu/python-industry-practices-bootcamp). Choose **Use this template → Create a new repository**. Create it under your account. Follow your tutor’s guidance on visibility.
2. In **your copy**, select **Code → HTTPS** and copy the URL. Replace YOUR-COPY-URL below with that URL.

```sh
git clone YOUR-COPY-URL mi4007-lab
cd mi4007-lab
git remote -v
```

Check that origin points to your account. Run all commands from this folder.

## 2. Run the baseline

On Windows use PowerShell.

```powershell
py -3 -m venv .venv
.venv\Scripts\python.exe -m unittest discover -s tests -v
.venv\Scripts\python.exe app.py
```

On macOS or Linux use Terminal.

```sh
python3 -m venv .venv
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python app.py
```

Expect **5 tests** and **OK**. Try A to add, L to list, C to complete and Q to quit. If your lab computer blocks virtual environments, skip the first line and use `py -3` or `python3` in place of the virtual environment executable. No downloads are needed once Python and Git are installed and the project is cloned.

## 3. Start the investigation

```sh
git switch -c fix/task-maintenance
```

Follow the [Session 1 lab sheet](docs/session-1-lab.md). Open `app.py` for the menu, `task_manager.py` for task operations and `tests/test_task_manager.py` for examples. Keep the pull request open in your own repository for the review on 7 January 2027.


## Task Title Validation

- Task titles must contain between 1 and 100 characters
  after trimming leading and trailing spaces.
- Empty titles and titles containing only spaces are rejected.
- Duplicate task titles are allowed.
- Invalid titles display a helpful error message.
- Rejected titles leave existing tasks unchanged.