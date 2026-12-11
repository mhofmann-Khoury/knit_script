knit-script
===========

.. image:: https://img.shields.io/pypi/v/knit-script.svg
   :target: https://pypi.org/project/knit-script/
   :alt: PyPI Version

.. image:: https://img.shields.io/pypi/pyversions/knit-script.svg
   :target: https://pypi.org/project/knit-script
   :alt: Python Version

.. image:: https://img.shields.io/badge/License-MIT-yellow.svg
   :target: https://opensource.org/licenses/MIT
   :alt: License

.. image:: https://img.shields.io/badge/type_checker-mypy-blue.svg
   :target: https://mypy-lang.org/
   :alt: Code style: MyPy

.. image:: https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white
   :target: https://github.com/pre-commit/pre-commit
   :alt: Pre-commit

KnitScript is a domain-specific programming language for writing V-bed knitting machine instructions.
The language is loosely based on conventions from Python 3 but includes support for controlling a knitting machine.
The code is interpreted into `knitout <https://textiles-lab.github.io/knitout/knitout.html>`_ which can then be processed into instructions for different types of knitting machines.

🧶 Overview
-----------

KnitScript is designed to make knitting machine programming accessible and intuitive.
While traditional knitout requires low-level instruction management, KnitScript provides:

- **High-level abstractions** for common knitting patterns, such as carriage passes, transfers, and cast-ons.
- **Python-like syntax** with functions, loops, conditionals, comprehensions, and imports.
- **Automatic carrier management** that inhooks yarns when they are first used.
- **Multi-sheet support** for layered structures such as tubes.
- **Python integration** for passing variables into patterns and importing Python modules.
- **Detailed error reporting** with the line of the KnitScript program that caused a failure.

The language compiles to standard knitout, which is simulated on a `virtual knitting machine <https://pypi.org/project/virtual-knitting-machine/>`_ to produce a `knit graph <https://pypi.org/project/knit-graphs/>`_ of the fabric.

Supports Python 3.12 through 3.14.
See :doc:`installation` to get started.

.. toctree::
   :maxdepth: 2
   :caption: Getting Started
   :hidden:

   installation
   quickstart

.. toctree::
   :maxdepth: 2
   :caption: Language Guide
   :hidden:

   language_reference
   machine_operations
   standard_library
   python_api

.. toctree::
   :maxdepth: 4
   :caption: API Reference
   :hidden:

   api/knit_script

.. toctree::
   :maxdepth: 1
   :caption: Project Information
   :hidden:

   dependencies
   related_projects
   acknowledgments
