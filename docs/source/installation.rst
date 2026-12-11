Installation
============

Requirements
------------

- **Python**: 3.12 through 3.14 (3.14.1 is excluded). Python 3.15 is not yet supported because the parser dependency, parglare, does not support it.
- **Operating System**: Any (OS independent).

Install from PyPI
-----------------

The easiest way to install KnitScript is from PyPI using pip:

.. code-block:: bash

   pip install knit-script

Or add it to a Poetry project:

.. code-block:: bash

   poetry add knit-script

This installs the latest stable release with all required dependencies (see :doc:`dependencies`).
To check which version is installed:

.. code-block:: python

   from importlib.metadata import version

   print(version("knit-script"))

Install from Test-PyPI
----------------------

To try an unreleased version, install from Test-PyPI.
The extra index lets pip find the dependencies, which are only published on PyPI:

.. code-block:: bash

   pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ knit-script

.. warning::
   Test-PyPI releases may be unstable and should only be used for testing purposes.

Development Installation
------------------------

To contribute to KnitScript, clone the repository and install it with `Poetry <https://python-poetry.org/>`_:

.. code-block:: bash

   git clone https://github.com/mhofmann-Khoury/knit_script.git
   cd knit_script
   poetry install --with dev,docs
   poetry run pre-commit install
   poetry run pytest

This installs:

- All runtime dependencies
- Development tools (black, ruff, isort, mypy, pytest, pre-commit)
- Documentation tools (Sphinx and the Read the Docs theme)

To install only the package from a clone, without Poetry, use ``pip install -e .``.

Building These Docs Locally
---------------------------

The API reference is generated from the docstrings with ``sphinx-apidoc`` and is not stored in the repository.
Generate it and then build the site with warnings treated as errors, as the documentation workflow does:

.. code-block:: bash

   poetry run sphinx-apidoc -o docs/source/api src/knit_script/ --force --module-first --separate --no-toc
   poetry run sphinx-build -b html docs/source docs/build/html -W --keep-going

Open ``docs/build/html/index.html`` to view the result.

Next Steps
----------

1. Follow the :doc:`quickstart` to knit your first pattern.
2. Review the :doc:`language_reference` for the complete syntax.
3. Explore :doc:`machine_operations` for machine control.
