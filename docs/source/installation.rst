Installation
============

This guide covers different methods for installing KnitScript depending on your use case.

📦 Standard Installation
------------------------

From PyPI (Recommended)
~~~~~~~~~~~~~~~~~~~~~~~

The easiest way to install KnitScript is from PyPI using pip:

.. code-block:: bash

   pip install knit-script

This installs the latest stable release with all required dependencies.

From Test-PyPI (Development Versions)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If you want to try unreleased features, you can install from Test-PyPI:

.. code-block:: bash

   pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ knit-script

.. note::
   Development versions may be unstable and are not recommended for production use.

🛠️ Development Installation
---------------------------

From Source (Latest)
~~~~~~~~~~~~~~~~~~~~

To get the latest development version (requires Python 3.12 or newer):

.. code-block:: bash

   git clone https://github.com/mhofmann-Khoury/knit_script.git
   cd knit_script
   pip install -e .

Development with All Dependencies
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For contributing to KnitScript development, use `Poetry <https://python-poetry.org/>`_:

.. code-block:: bash

   git clone https://github.com/mhofmann-Khoury/knit_script.git
   cd knit_script
   poetry install --with docs
   poetry run pre-commit install
   poetry run pytest

This installs:

- All runtime dependencies
- Development tools (black, ruff, isort, mypy, pytest)
- Documentation generation tools (Sphinx)
- Pre-commit hooks for code quality

Next Steps
----------

After successful installation:

1. Read the :doc:`quickstart` guide for your first pattern
2. Review the :doc:`language_reference` for complete syntax documentation
