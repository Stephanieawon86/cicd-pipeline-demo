from setuptools import setup

setup(
    name="cicd-pipeline-demo",
    version="0.1.0",
    py_modules=["app"],
    entry_points={"console_scripts": ["demo=app:main"]},
)
