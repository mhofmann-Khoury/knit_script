Dependencies
============

🐍 Python Version Requirements
------------------------------

This package requires **Python 3.12 through 3.14** (``>=3.12,<3.15``, excluding 3.14.1).
Python 3.15 cannot be used yet because parglare does not support it.

**Supported Python Versions:**

.. list-table::
   :widths: 20 20
   :header-rows: 1

   * - 3.12
     - ✅ Supported
   * - 3.13
     - ✅ Supported
   * - 3.14
     - ✅ Supported

📦 Runtime Dependencies
-----------------------

The following packages are automatically installed with knit-script:

**Core Dependencies**

- **parglare** >=0.21.1 - Parser generator library for processing the Knit Script grammar
- **knitout-interpreter** >=0.2.0 - Knitout processing and execution
- **virtual-knitting-machine** >=0.1.0 - Virtual machine simulation engine
- **knit-graphs** >=0.2.0 - Knitting graph data structures for fabric representation

🛠️ Development Dependencies
---------------------------

Installed with ``poetry install --with dev,docs``:

- **pytest**, **mypy**, **ruff**, **black**, **isort**, **pre-commit** - testing, type checking, linting, and formatting
- **sphinx**, **sphinx-rtd-theme**, **sphinx-autoapi**, **myst-parser** - documentation generation

For more information about the broader knitting software ecosystem, see :doc:`related_projects`.
