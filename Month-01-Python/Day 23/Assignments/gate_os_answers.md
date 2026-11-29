# Day 23 - GATE CS / OS: File System Concepts

## Explain absolute and relative paths with examples
- **Absolute path:** the complete path from the root of the file system. It identifies the
  file no matter what the current working directory is.
  - Windows: `C:\Users\Student\Documents\data.txt`
  - Linux/macOS: `/home/student/documents/data.txt`
- **Relative path:** a path interpreted from the *current working directory*. Its meaning
  changes if the working directory changes.
  - `data\students.txt` (Windows) or `data/students.txt`
  - `..` means the parent directory, `.` the current directory.

Example: if the current directory is `C:\Users\Student`, then the relative path
`Documents\data.txt` points to `C:\Users\Student\Documents\data.txt`.

In Python, `open("students.txt")` uses a relative path (from where the program is run).

## Differentiate files and directories
| | File | Directory |
|---|---|---|
| Holds | Data (text, program, image...) | Names of files and other directories (entries mapping name -> file) |
| Purpose | Store information | Organize files into a hierarchy |
| Example | `students.txt` | `StudentMarksManagement/` |
| Operations | open, read, write, append, close, delete | list, create, remove, rename, search, traverse |

A directory is itself a special kind of file that the OS maintains, containing entries
with file names and pointers to file metadata (e.g. inodes).

## Explain read, write and execute permissions
| Permission | On a file | On a directory |
|---|---|---|
| Read (r) | View the file's contents | List the names inside |
| Write (w) | Modify or delete the contents | Create, delete or rename entries inside |
| Execute (x) | Run it as a program or script | Enter it / access items through it (`cd`) |

Permissions are set separately for the owner, group and others. In Unix, e.g. `rwxr-xr--`
= 754: the owner can read, write and execute; the group can read and execute; others can
only read. Execute is what lets a user run an executable file.
