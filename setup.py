import pathlib

from setuptools import find_packages, setup

here = pathlib.Path(__file__).parent.resolve()
long_description = (here / "README.md").read_text(encoding="utf-8")

setup(
    name="busbar-admin",
    version="0.5.0",
    description="A client library for accessing Busbar Admin API",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(include=["busbar_admin", "busbar_admin.*"]),
    license="Apache-2.0",
    classifiers=[
        "License :: OSI Approved :: Apache Software License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3.14",
    ],
    project_urls={
        "Source": "https://github.com/GetBusbar/busbar-python",
        "Issues": "https://github.com/GetBusbar/busbar-python/issues",
    },
    python_requires=">=3.10, <4",
    install_requires=["httpx2 >= 2.13.1, < 3", "attrs >= 22.2.0"],
    package_data={"busbar_admin": ["py.typed"]},
)
