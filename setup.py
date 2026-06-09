from setuptools import setup, find_packages

setup(
    name="Devops_with_AgenticAI",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "fastapi",
        "ollama",
        "pytest"
            ],

    author="Sushant Sur",
    description="Devops_with_AgenticAI",
    python_requires=">=3.12",
)
