from importlib.metadata import version, PackageNotFoundError
for name in ("numpy", "pandas", "matplotlib"):
    try:
        print(f"{name}: {version(name)}")
    except PackageNotFoundError:
        print(f"{name}: not installed")
