import runpy
import os

def main():
    """Run the legacy implementation preserved at the repository root.

    This keeps the original behavior while providing a clean package
    entrypoint for `python -m src.vic` or the root `vic.py` launcher.
    """
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
    legacy_path = os.path.join(repo_root, 'vic_legacy.py')
    if not os.path.exists(legacy_path):
        raise FileNotFoundError(f"Legacy implementation not found: {legacy_path}")
    runpy.run_path(legacy_path, run_name="__main__")


if __name__ == '__main__':
    main()
