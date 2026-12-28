# Task 1: Git and GitHub Workflow

## Repository
GitHub: https://github.com/dradya/Git_and_GitHub_Adya_Tirvir

## Steps completed
1. Created a GitHub repository.
2. Generated and configured an SSH key.
3. Verified GitHub SSH authentication.
4. Cloned the repository locally.
5. Created the personal branch `dradya`.
6. Added the Flask and MongoDB application files.
7. Committed the project using Git.
8. Pushed the personal branch to GitHub.

## Initial commit
Commit: 1a3cacc
Message: Initial Flask project setup

## Screenshots
See the screenshots folder for Git installation and SSH authentication evidence.

 

## Task 2: Branching, JSON Update and Merge Conflict Resolution

### Steps completed

1. Created a new branch named `dradya_new` from `main`.
2. Updated `data.json` with two additional student records.
3. Validated the JSON structure using PowerShell.
4. Committed and pushed the changes to GitHub.
5. Switched to `main` and independently modified the fourth student record.
6. Committed and pushed the conflicting change on `main`.
7. Merged `dradya_new` into `main`.
8. Resolved the merge conflict by accepting the incoming `dradya_new` version using `git checkout --theirs data.json`.
9. Verified that the final JSON contained all five records.
10. Committed and pushed the resolved merge.

### Important commits

| Commit | Description |
|---|---|
| `e969849` | Update JSON data for API endpoint |
| `3aa0961` | Modify JSON data on main branch |
| `fa6d64c` | Merge dradya_new and resolve data.json conflict |

### Final result

The `main` branch contains the five-record JSON dataset from `dradya_new`. The merge conflict was successfully resolved and pushed to GitHub.