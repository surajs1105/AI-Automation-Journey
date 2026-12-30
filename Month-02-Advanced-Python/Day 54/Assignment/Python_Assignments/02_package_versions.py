from importlib.metadata import version, PackageNotFoundError
for name in ["numpy", "pandas", "matplotlib"]:
    try:
        print(name, version(name))
    except PackageNotFoundError:
        print(name, "not installed")
