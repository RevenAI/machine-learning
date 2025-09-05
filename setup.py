import os

structure = {
    "app": {
        "__init__.py": "",
        "main.py": "",
        "models": {
            "__init__.py": "",
            "summarizer.py": "",
            "analyzer.py": "",
            "sentiment.py": "",
        },
        "utils": {
            "__init__.py": "",
            "preprocessor.py": "",
            "fetcher.py": "",
            "visualizer.py": "",
        },
        "static": {
            "css": {
                "style.css": "",
            },
            "js": {
                "script.js": "",
            },
        },
        "templates": {
            "index.html": "",
        },
        "tests": {
            "__init__.py": "",
            "test_summarizer.py": "",
            "test_analyzer.py": "",
            "test_sentiment.py": "",
        },
    },
    "data": {
        "raw": {},
        "processed": {},
    },
    "models": {
        "saved_models": {},
    },
    "requirements.txt": "",
    "config.py": "",
    "README.md": "",
    "run.py": "",
}


def create_structure(base, struct):
    for name, content in struct.items():
        path = os.path.join(base, name)
        if isinstance(content, dict):
            os.makedirs(path, exist_ok=True)
            create_structure(path, content)
        else:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)

if __name__ == "__main__":
    project_root = "NewsNexus"
    os.makedirs(project_root, exist_ok=True)
    create_structure(project_root, structure)
    print(f"✅ Project structure created in: {os.path.abspath(project_root)}")
