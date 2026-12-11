# knit-script

[![PyPI - Version](https://img.shields.io/pypi/v/knit-script.svg)](https://pypi.org/project/knit-script)
[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/knit-script.svg)](https://pypi.org/project/knit-script)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: MyPy](https://img.shields.io/badge/type_checker-mypy-blue.svg)](https://mypy-lang.org/)
[![Pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white)](https://github.com/pre-commit/pre-commit)

KnitScript is a domain-specific programming language for writing V-bed knitting machine instructions.
It has a Python-like syntax with knitting-specific extensions and compiles to [knitout](https://textiles-lab.github.io/knitout/knitout.html), which can be processed into instructions for different types of knitting machines.

**📖 Documentation: https://mhofmann-khoury.github.io/knit_script/**

## 🧶 Features

- High-level abstractions for carriage passes, transfers, and carriers, with automatic carrier management
- Python-like syntax: functions, loops, conditionals, comprehensions, and imports
- Multi-sheet (gauge) support for layered structures such as tubes
- A standard library of cast-ons, bind-offs, and stockinette helpers
- Built on [virtual-knitting-machine](https://pypi.org/project/virtual-knitting-machine/), [knitout-interpreter](https://pypi.org/project/knitout-interpreter/), and [knit-graphs](https://pypi.org/project/knit-graphs/)

## 📦 Installation

Requires Python 3.12 through 3.14.

```bash
pip install knit-script
```

See the [installation guide](https://mhofmann-khoury.github.io/knit_script/installation.html) for Test-PyPI and development installs.

## 🏃 Quick Start

Save this KnitScript pattern as `stockinette.ks`:

```knitscript
// Simple stockinette scarf pattern
width = 10;

with Carrier as c1:{
  in Leftward direction:{
    tuck Front_Needles[1:width:2];
  }
  in reverse direction:{
    tuck Front_Needles[0:width:2];
  }

  releasehook;
  for _ in range(10):{
    in reverse direction:{
      knit Loops;
    }
  }
}
cut c1;
```

Then compile it to knitout from Python:

```python
from knit_script.interpret_knit_script import knit_script_to_knitout

knit_graph, machine = knit_script_to_knitout(pattern="stockinette.ks", out_file_name="stockinette.k")
```

Continue with the [quick start](https://mhofmann-khoury.github.io/knit_script/quickstart.html), the [language reference](https://mhofmann-khoury.github.io/knit_script/language_reference.html), and the [machine operations guide](https://mhofmann-khoury.github.io/knit_script/machine_operations.html).

## 📄 License

MIT License. See [LICENSE](LICENSE).

## 🙏 Acknowledgments

Developed at the Northeastern University ACT Lab and supported by NSF grants 2341880 and 2327137.
See the [acknowledgments](https://mhofmann-khoury.github.io/knit_script/acknowledgments.html) for details and citation information.
