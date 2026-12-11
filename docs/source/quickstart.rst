Quick Start
===========

This guide walks through creating and compiling your first KnitScript pattern.
It assumes KnitScript is already installed (see :doc:`installation`).

🧶 Your First Pattern
---------------------

Basic Stockinette
~~~~~~~~~~~~~~~~~

Create a file called ``stockinette.ks``:

.. code-block:: knitscript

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

Then convert it to knitout from Python:

.. code-block:: python

   from knit_script.interpret_knit_script import knit_script_to_knitout

   knit_graph, machine = knit_script_to_knitout(
       pattern="stockinette.ks",
       out_file_name="stockinette.k",
   )

The function returns the knit graph of the fabric and the final state of the virtual knitting machine.
See :doc:`python_api` for all of its options, including passing the pattern as a string.

Understanding the Pattern
~~~~~~~~~~~~~~~~~~~~~~~~~

``width = 10;``
   Declares a variable. Statements end with a semicolon and blocks are wrapped in curly braces.

``with Carrier as c1:{ ... }``
   Sets carrier 1 as the active working carrier inside the block.
   Carriers are brought in with an inhook automatically the first time they are used.

``in Leftward direction:{ ... }``
   Groups the operations inside into a single carriage pass that moves in the given direction.
   ``reverse`` means the opposite of the last carriage pass and ``current`` means the same direction.

``Front_Needles[1:width:2]``
   Selects needles with Python-style slicing: every other front-bed needle from 1 up to (but not including) ``width``.

``releasehook;``
   Releases the carrier from the yarn-inserting hook. If no carrier is on the hook, this does nothing.

``knit Loops;``
   ``Loops`` is the set of needles currently holding loops, so every loop is knit.

``cut c1;``
   Outhooks carrier 1 to cut the yarn.

See :doc:`language_reference` for the complete list of needle sets.

🔄 Adding Complexity
--------------------

Parameterized Patterns
~~~~~~~~~~~~~~~~~~~~~~

Extra keyword arguments passed from Python are available as variables in the pattern:

.. code-block:: python

   knit_graph, machine = knit_script_to_knitout(
       pattern="stockinette.ks",
       out_file_name="custom_stockinette.k",
       width=20,
       height=50,
   )

.. code-block:: knitscript

   // width and height are provided by Python
   with Carrier as c1:{
     in Leftward direction:{
       tuck Front_Needles[1:width:2];
     }
     in reverse direction:{
       tuck Front_Needles[0:width:2];
     }
     releasehook;
     for _ in range(height):{
       in reverse direction:{
         knit Loops;
       }
     }
   }
   cut c1;

Functions
~~~~~~~~~

Functions make patterns reusable:

.. code-block:: knitscript

   // Function for alternating tuck cast-on
   def alt_tuck_cast_on(width = 10):{
     in Leftward direction:{
       tuck Front_Needles[1:width:2];
     }
     in reverse direction:{
       tuck Front_Needles[0:width:2];
     }
   }

   with Carrier as c1:{
     alt_tuck_cast_on(20);
     releasehook;
     for row in range(5):{
       in reverse direction:{
         knit Loops;
       }
     }
   }
   cut c1;

KnitScript also ships a :doc:`standard library <standard_library>` of cast-ons, bind-offs, and stockinette helpers.

Multi-Sheet Knitting
~~~~~~~~~~~~~~~~~~~~

Gauge and sheets knit layered structures, such as a tube, without tracking transfers by hand:

.. code-block:: knitscript

   // Two-layer tube pattern
   width = 20;

   with Carrier as c1, Gauge as 2:{
     // Front of tube (Sheet 0)
     with Sheet as s0:{
       in Leftward direction:{
         tuck Front_Needles[0:width:2];
         tuck Back_Needles[1:width:2];
       }
       releasehook;
     }

     // Back of tube (Sheet 1)
     with Sheet as s1:{
       in reverse direction:{
         tuck Front_Needles[0:width:2];
         tuck Back_Needles[1:width:2];
       }
     }

     // Knit both layers
     for _ in range(5):{
       with Sheet as s0:{
         in reverse direction:{ knit Loops; }
       }
       with Sheet as s1:{
         in reverse direction:{ knit Loops; }
       }
     }
   }
   cut c1;

Next Steps
----------

1. Learn the syntax in the :doc:`language_reference`.
2. See every machine operation in :doc:`machine_operations`.
3. Reuse common patterns from the :doc:`standard_library`.
4. Control compilation from Python with the :doc:`python_api`.
