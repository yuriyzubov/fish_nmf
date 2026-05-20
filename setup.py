from setuptools import setup

setup(
    name="eval-em-nmf-zapbench",
    version="0.1.0",
    description="Dependencies for the EM/NMF/Zapbench evaluation notebook",
    python_requires=">=3.11",
    py_modules=[],
    install_requires=[
        "numpy==2.4.4",
        "scipy==1.17.1",
        "matplotlib==3.10.9",
        "zarr==3.1.6",
        "fsspec==2026.4.0",
        "s3fs==2026.4.0",
        "ipywidgets==8.1.8",
        "ipython==9.12.0",
    ],
)
