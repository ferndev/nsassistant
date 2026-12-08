# Python course examples

Each file path shown in the app is relative to this folder. This folder is ready to become the root of the companion GitHub repository. Until there is a published copy, use the files here or type the examples from the lessons.

## Basics of Python Programming

Use Python 3. Open a terminal in `basics` and run `python 01_first_script.py`. Run the other examples in filename order. On systems where the launcher is named `python3` or `py`, use that name in place of `python`. Examples 09 and 10 prompt for input. Example 11 writes `practice-result.txt` in your current folder.

## Intermediate to Advanced Python Programming

Run the short examples in `intermediate/concepts` as you reach them. To run the example in `test_07_first_check.py`, open a terminal in that folder and run `python -m unittest test_07_first_check -v`.

Each subfolder under `intermediate/project` is a separate checkpoint. Open a terminal in the folder for the lesson and use the corresponding command.

| Folder | Command |
| --- | --- |
| 01 | `python report.py` |
| 02 | `python report.py` |
| 03 | `python report.py` |
| 04 | `python report.py marks.csv` |
| 05 | `python -m unittest -v` |
| 06 | `python preview.py` |
| 07 | `python batch.py` |

Checkpoints 04 onwards also accept `python report.py marks.csv`. The CSV files contain fictional marks. Make a copy of a checkpoint before modifying it.

## Python for Data Science

Use a Python environment with NumPy, pandas and Matplotlib. Install them with `python -m pip install numpy pandas matplotlib`. Checkpoints 05 through 07 also require PyTorch. Use the [PyTorch installer instructions](https://pytorch.org/get-started/locally/) for your platform, or use a notebook that already has these libraries.

Open a terminal in `data-science` and run `python 00_python_bridge.py`. Continue with each numbered file as you reach its lesson. Each checkpoint includes the earlier setup it needs and uses fictional market data. The scatter and evaluation checkpoints open chart windows.
