# pip and Package Management
```powershell
python -m pip install numpy pandas matplotlib
python -m pip list
python -m pip show numpy
python -m pip freeze
python -m pip freeze > requirements.txt
python -m pip install -r requirements.txt
python -m pip install --upgrade numpy
python -m pip uninstall numpy
```
Use `python -m pip` to target the active interpreter. `pip install -r requirements.txt` installs every listed dependency.
