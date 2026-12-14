import pathlib

from setuptools import find_packages, setup

here = pathlib.Path(__file__).parent.resolve()
long_description = (here / "README.md").read_text(encoding="utf-8")

setup(
    name="busbar-admin",
    version="0.1.0",
    description="A client library for accessing Busbar Admin API",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(include=["busbar_admin", "busbar_admin.*"]),
    python_requires=">=3.10, <4",
    install_requires=["httpx2 >= 2.13.1, < 3", "attrs >= 22.2.0"],
    package_data={"busbar_admin": ["py.typed"]},
)
