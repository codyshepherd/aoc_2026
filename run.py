import importlib

solutions_implemented = [
    ("1", {"reverse": True}),
    ("1", {"reverse": False}),
    ("2", {}),
]


if __name__ == "__main__":

    for solution, kwargs in solutions_implemented:
        module = importlib.import_module(f"solutions.{solution}")
        module.main(**kwargs)

