---
original: 3edabc66a0a2
---
# Shared appendix · local contribution rehearsal

Optional and outside class hours. Use a terminal with a POSIX shell and Git in a directory of your own outside any repository. No account or connection needed. Before each command predict what changes. Run one line at a time.

```sh
pwd
mkdir pathsto-practica && cd pathsto-practica
```

If creating or changing directories fails, **stop**. Check with the second `pwd` that you are in the new directory before writing.

```sh
pwd
printf '%s\n' 'Plan' > plan.txt
ls
cat plan.txt
git init
git status --short
git add plan.txt
git -c user.name=Practice -c user.email=practice@example.invalid commit -m "docs: record plan"
printf '%s\n' 'Check' >> plan.txt
git diff -- plan.txt
git log -1 --oneline
git status --short
```

Check that the file contains the plan, the history shows one revision and the diff adds one uncommitted line. The practice name and email apply only to that command. Do not publish this rehearsal.

To propose a real improvement, work on your own branch of a project copy. Repeat the class check, review `git diff` and `git status --short`, select only the intended files and review `git diff --cached` before committing with your own identity. Describe how to reproduce the test in your proposal.

Further reading, links only: Athalye, Gjengset and Gonzalez Ortiz, The Missing Semester 2020, [shell](https://missing.csail.mit.edu/2020/course-shell/) and [Git](https://missing.csail.mit.edu/2020/version-control/), [CC BY-NC-SA 4.0](https://missing.csail.mit.edu/license/); Chacon and Straub, [Pro Git, chapter 2](https://git-scm.com/book/en/v2), [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/). Original exercise.
