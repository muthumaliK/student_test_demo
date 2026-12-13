# Session 1 — Maintaining the task manager

Start with the [setup instructions](../README.md). Record your test command and baseline result. Work with fictional data. Keep credentials and personal details out of Git.

## Ticket 1 — The wrong task changes

Two tasks may share a title. Each has its own ID. Completing one must leave every other task unchanged.

1. Start a fresh session. Choose A and enter `Read notes`. Repeat with exactly the same title.
2. Choose L and record both IDs. Choose C, enter `2`, then choose L again. Record the actual result. You expect task 1 to be open and task 2 to be done.
3. Trace the operation from the menu into the task manager. Use a breakpoint or temporary print to compare the requested ID with the ID that changes. Explain the cause.
4. Add a test to the existing test class. Check both tasks. Run the suite before editing the application and save the failure. Does it fail for the reason you expected?
5. Make a focused fix. Keep duplicate titles valid. Remove diagnostic output, run the entire suite again and repeat the menu scenario.

```sh
git diff
git add task_manager.py tests/test_task_manager.py
git diff --staged
git commit -m "Complete only the selected task when titles match"
```

## Ticket 2 — Validate titles before saving

Try the cases below before editing. Add automated checks for each rule. In Python you can make a long string with `"a" * 101`.

| Input | Required behaviour |
| --- | --- |
| Empty string or only spaces | Reject each with a helpful message |
| One character | Accept |
| Spaces around Read notes | Store Read notes without outer spaces |
| 100 characters after trimming | Accept |
| 101 characters after trimming | Reject with a helpful message |

Validate in `add_task` so callers get the same protection as menu users. Raise `ValueError` for invalid titles. The menu already handles this exception. Verify that a rejected title leaves the existing list unchanged and that the menu still works. Explain what checking input prevents here.

## Submit your change

Document the new title rule in the README. Run the full suite and record the result. Review all changed files and stage only your work. If you changed other relevant files, add them by name too.

```sh
git status
git add README.md task_manager.py tests/test_task_manager.py
git diff --staged
git commit -m "Validate trimmed task titles and test length limits"
git push -u origin fix/task-maintenance
```

In your own GitHub copy, open **Pull requests → New pull request**. Choose your own `main` as the base and `fix/task-maintenance` as the compare branch. Complete the template and leave the pull request open. Share its link through your tutor’s submission route. If private, arrange reviewer access with your tutor.

Bring your test evidence and one question for a three-minute walkthrough on 7 January. If stuck, bring your last working step and the error. Optional extension — ask a peer to review your change and record what you learnt.
