# Day 23 - GATE OS: absolute vs relative paths, directories, file permissions
import os
import stat
import tempfile

# Work in a temporary directory so nothing is left behind
with tempfile.TemporaryDirectory() as tmp:
    os.chdir(tmp)
    os.mkdir("data")                                   # a directory
    with open(os.path.join("data", "students.txt"), "w") as f:   # a file in it
        f.write("101,Amit,85\n")

    # Relative path: from the current working directory
    relative = os.path.join("data", "students.txt")
    # Absolute path: complete path from the root of the file system
    absolute = os.path.abspath(relative)

    print("Relative path:", relative)
    print("Absolute path:", absolute)
    print("Is directory 'data'?        ", os.path.isdir("data"))
    print("Is file 'students.txt'?     ", os.path.isfile(relative))
    print("Directory listing of data/: ", os.listdir("data"))
    print("Same file via both paths?   ", os.path.samefile(relative, absolute))

    # Permissions: read (r), write (w), execute (x)
    path = relative
    os.chmod(path, 0o644)             # rw-r--r--
    print("\nPermissions 644:", stat.filemode(os.stat(path).st_mode))
    print("Readable:", os.access(path, os.R_OK),
          "| Writable:", os.access(path, os.W_OK),
          "| Executable:", os.access(path, os.X_OK))

    os.chmod(path, 0o755)             # rwxr-xr-x
    print("Permissions 755:", stat.filemode(os.stat(path).st_mode))
    print("Executable now:", os.access(path, os.X_OK))

    os.chdir("/")                     # leave the temp dir before it is deleted
