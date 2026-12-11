Python API
==========

KnitScript patterns are compiled from Python with ``knit_script_to_knitout``.

Converting a Pattern
--------------------

.. code-block:: python

   from knit_script.interpret_knit_script import knit_script_to_knitout

   knit_graph, machine = knit_script_to_knitout(
       pattern="stockinette.ks",
       out_file_name="stockinette.k",
       pattern_is_filename=True,
   )

``pattern``
   The path of a ``.ks`` file, or the program text itself when ``pattern_is_filename=False``.

``out_file_name``
   Where to write the generated knitout, by convention with a ``.k`` extension.

``pattern_is_filename``
   Defaults to ``True``. Set to ``False`` to pass the KnitScript program as a string.

``python_variables``
   Any other keyword arguments become variables in the pattern (see the parameterized example in the :doc:`quickstart`).

The function returns a tuple of the ``Knit_Graph`` of the fabric (from `knit-graphs <https://pypi.org/project/knit-graphs/>`_) and the final ``Knitting_Machine`` state (from `virtual-knitting-machine <https://pypi.org/project/virtual-knitting-machine/>`_).

Patterns can also be passed as strings, which is useful for short programs and tests:

.. code-block:: python

   knit_graph, machine = knit_script_to_knitout(
       pattern="Carrier = c1; in Leftward direction:{ tuck Front_Needles[0:5]; } releasehook; cut c1;",
       out_file_name="tucks.k",
       pattern_is_filename=False,
   )

Return Values
-------------

``knit_script_to_knitout_with_return`` also gives back the value returned by a top-level ``return`` statement in the pattern:

.. code-block:: python

   from knit_script.interpret_knit_script import knit_script_to_knitout_with_return

   knit_graph, machine, result = knit_script_to_knitout_with_return(
       pattern="return 3 + 4;",
       out_file_name="result.k",
       pattern_is_filename=False,
   )
   print(result)  # 7

Machine Specification
---------------------

``knit_script_to_knitout`` accepts a ``knitout_machine_spec`` (a ``Knitout_Machine_Specification`` from `knitout-interpreter <https://pypi.org/project/knitout-interpreter/>`_) to change the machine being targeted, such as its maximum racking:

.. code-block:: python

   from knitout_interpreter.knitout_execution_structures.Knitout_Knitting_Machine import Knitout_Machine_Specification

   knit_graph, machine = knit_script_to_knitout(
       pattern="stockinette.ks",
       out_file_name="stockinette.k",
       knitout_machine_spec=Knitout_Machine_Specification(maximum_rack=6),
   )

Logging
-------

Messages from ``print`` statements, warnings, and errors are written to loggers that output to the console by default.
Pass your own to redirect them, for example to a file:

.. code-block:: python

   from knit_script.knit_script_interpreter.knitscript_logging.knitscript_logger import (
       Knit_Script_Logger,
       KnitScript_Error_Log,
       KnitScript_Warning_Log,
   )

   knit_graph, machine = knit_script_to_knitout(
       pattern="stockinette.ks",
       out_file_name="stockinette.k",
       info_logger=Knit_Script_Logger(log_to_console=False, log_to_file=True),
       warning_logger=KnitScript_Warning_Log(log_to_console=False, log_to_file=True),
       error_logger=KnitScript_Error_Log(log_to_console=True),
   )

Debugging
---------

Attach a ``Knit_Script_Debugger`` to step through a pattern.
After the run, ``machine_snapshots`` maps each paused line number to the state of the machine at that line:

.. code-block:: python

   from knit_script.debugger.knitscript_debugger import Knit_Script_Debugger

   debugger = Knit_Script_Debugger()
   debugger.step()  # pause on every statement
   knit_script_to_knitout(pattern="stockinette.ks", out_file_name="stockinette.k", debugger=debugger)
   print(debugger.machine_snapshots.keys())

Errors
------

Errors raised while running a pattern include the KnitScript statement and line that failed.
Exceptions from the virtual machine (for example an invalid carriage pass) and ``AssertionError`` from ``assert`` statements propagate to the Python caller.
