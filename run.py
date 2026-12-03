import importlib

solutions_implemented = [
    ("1", {"reverse": True}),
    ("1", {"reverse": False}),
    ("2", {"max": False}),
    ("2", {"max": True}),
    ("3", {"rotation": False}),
    ("3", {"rotation": True}),
]


if __name__ == "__main__":

    for solution, kwargs in solutions_implemented:
        module = importlib.import_module(f"solutions.{solution}")
        module.main(**kwargs)

