from setuptools import setup, find_packages

setup(
    name='dep-graph-viz',
    version='0.1.0',
    packages=find_packages(),
    install_requires=['click>=8.1.0', 'graphviz>=0.20', 'requests>=2.28.0'],
    entry_points={
        'console_scripts': ['dep-graph-viz=dep_graph_viz.cli:main'],
    },
    author='Dominik Stocker',
    python_requires='>=3.8',
)
