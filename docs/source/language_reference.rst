Language Reference
==================

Complete syntax reference for the KnitScript programming language.
Machine instructions (``knit``, ``xfer``, ``drop``, gauge, sheets, and so on) are covered in :doc:`machine_operations`.

📝 Basic Syntax
---------------

Statements end with a semicolon, and blocks of statements are wrapped in curly braces.
Whitespace and indentation are not significant.

Comments
~~~~~~~~

KnitScript uses double-slash comments like Java or JavaScript:

.. code-block:: knitscript

   // This is a single-line comment
   width = 20;  // End-of-line comment

Variable Assignment
~~~~~~~~~~~~~~~~~~~

Variables are dynamically typed following Python conventions:

.. code-block:: knitscript

   // Basic types
   width = 20;              // Integer
   gauge_size = 14.5;       // Float
   yarn_color = "blue";     // String
   is_finished = True;      // Boolean

   // Collections
   needle_list = [1, 2, 3, 4];           // List
   pattern_dict = {"a": 1, "b": 2};      // Dictionary

String Formatting
~~~~~~~~~~~~~~~~~

KnitScript supports Python-style f-strings:

.. code-block:: knitscript

   name = "scarf";
   width = 20;
   message = f"Knitting {name} with {width} stitches";

   // Multi-expression formatting
   message = f"Pattern: {name}, Width: {width}, Total: {width * 2}";

Comprehensions
~~~~~~~~~~~~~~

Lists and dictionaries can be built with Python-style comprehensions:

.. code-block:: knitscript

   every_other_loop = [l for l in Loops[::2]];
   dictionary_of_loops = {fl:Back_Needles[fl.position] for fl in Front_Loops};
   list_with_condition = [bl for bl in Back_Loops if bl.position % 2 == 0];

🔧 Variables and Scoping
------------------------

Local Variables
~~~~~~~~~~~~~~~

Variables declared in functions are local to that scope:

.. code-block:: knitscript

   def knit_rectangle(width, height):{
      row_count = 0;  // Local variable
      for row in range(height):{
          in reverse direction:{ knit Loops; }
          row_count = row_count + 1;
      }
      return row_count;
   }

Global Variables
~~~~~~~~~~~~~~~~

Prefix an assignment with ``global`` to declare a variable in the global scope, where every function can read and update it:

.. code-block:: knitscript

   // Declare a variable in the global scope
   global stitch_count = 0;

   def add_stitches(n):{
       global stitch_count = stitch_count + n; // update the global from inside a function
   }

   add_stitches(5);
   add_stitches(3);
   assert stitch_count == 8, "Both calls updated the global";

Machine State Variables
~~~~~~~~~~~~~~~~~~~~~~~

Special variables control the machine configuration:

.. code-block:: knitscript

   Gauge = 2;         // Number of sheets to work with
   Sheet = 0;         // Active sheet (0 to Gauge-1)
   Carrier = c1;      // Active carrier
   Racking = 0.0;     // Bed alignment. Negative values are leftward. Positive values are rightward.

See :doc:`machine_operations` for how each of these is used.

🎛️ Control Flow
---------------

Conditionals
~~~~~~~~~~~~~~

.. code-block:: knitscript

   width = 5;
   if width > 20:{
      return "Wide pattern";
   }
   elif width > 10:{
      return "Medium pattern";
   }
   else:{
      return "Narrow pattern";
   }

A ``return`` outside of a function ends the program and gives the value back to Python (see :doc:`python_api`).

Loops
~~~~~

**For loops** iterate over ranges and collections:

.. code-block:: knitscript

   // Range-based iteration
   Carrier = c1;
   for row in range(10):{
       in reverse direction:{ knit Loops; }
   }

   // Collection iteration
   for needle in Front_Needles[0:10]:{
       print needle;
   }

   // Multiple variables (unpacking)
   coordinates = [[0, 5], [1, 6], [2, 7]];
   for x, y in coordinates:{
       print f"Position: {x}, {y}";
   }

**While loops** repeat while a condition holds:

.. code-block:: knitscript

   Carrier = c1;
   height = 10;
   row = 0;
   while row < height:{
       in reverse direction:{ knit Loops; }
       row = row + 1;
   }

🔨 Functions
------------

Function Definition
~~~~~~~~~~~~~~~~~~~

Parameters may have default values:

.. code-block:: knitscript

   // Function with parameters and defaults
   def cable_cross(width = 4, cable_dir = "right"):{
       if cable_dir == "right":{
           xfer Front_Needles[0:width/2] 2 to Right to back bed;
       }
       else:{
           xfer Front_Needles[width/2:width] 2 to Left to back bed;
       }

       in reverse direction:{ knit Loops; }

       xfer Back_Loops across to front bed;
       return width;
   }

Function Calls
~~~~~~~~~~~~~~

.. code-block:: knitscript

   Carrier = c1;
   // Call with positional arguments
   cable_cross(8);

   // Call with keyword arguments
   cable_cross(width=6, cable_dir="left");

   // Mixed arguments
   cable_cross(8, cable_dir="left");

Return Values
~~~~~~~~~~~~~

.. code-block:: knitscript

   def calculate_remainder(total_width, pattern_width):{
       remainder = total_width % pattern_width;
       return remainder;
   }

   // Use return values
   extra = calculate_remainder(40, 6);
   print f"Pattern has {extra} extra stitches";

📦 Imports
----------

``import`` loads Python modules, KnitScript modules from the :doc:`standard library <standard_library>`, and ``.ks`` files that sit in the same directory as the pattern being run.
The module is accessed by name (or by alias with ``as``):

.. code-block:: knitscript

   // Import a module from the KnitScript standard library
   import cast_ons;
   Carrier = c1;
   cast_ons.alt_tuck_cast_on(10, knit_lines=1, tuck_lines=1);

   // Import a Python module under an alias
   import random as rnd;
   pick = rnd.randint(1, 6);
   assert pick >= 1;

🎯 Needle Selection
-------------------

Built-in Needle Sets
~~~~~~~~~~~~~~~~~~~~

KnitScript provides these needle-set variables:

.. list-table::
   :widths: 30 70
   :header-rows: 1

   * - Variable
     - Contents
   * - ``Front_Needles``, ``Back_Needles``
     - All needles on the front or back bed
   * - ``Front_Sliders``, ``Back_Sliders``
     - All slider needles on the front or back bed
   * - ``Needles``
     - All needles (front then back)
   * - ``Sliders``
     - All slider needles (front then back)
   * - ``Loops``
     - All needles holding loops (front bed loops, then back bed loops)
   * - ``Front_Loops``, ``Back_Loops``
     - Needles holding loops on the front or back bed
   * - ``Slider_Loops``
     - All loops on slider beds (front then back)
   * - ``Front_Slider_Loops``, ``Back_Slider_Loops``
     - All loops on the front or back slider bed
   * - ``Last_Pass``
     - The needles used in the last carriage pass, in order of operation. A transfer pass produces a dictionary from start needles to target needles.

Needles are also written directly as ``f1`` (front bed, needle 1), ``b3`` (back bed), ``fs2`` (front slider), and ``bs2`` (back slider).

Array Slicing
~~~~~~~~~~~~~

Use Python-style slicing to select needle ranges:

.. code-block:: knitscript

   print Front_Needles[0:10];     // Needles 0-9
   print Front_Needles[5:];       // Needle 5 to end
   print Front_Needles[:15];      // Start to needle 14
   print Front_Needles[::2];      // Every other needle
   print Front_Needles[1:20:3];   // Every 3rd needle from 1 to 19

🔄 Advanced Control Flow
------------------------

Exception Handling
~~~~~~~~~~~~~~~~~~

.. code-block:: knitscript

   try:{
       assert False;
   }
   catch Exception as e:{
       print f"Assertion failed: {e}";
   }

Assertions
~~~~~~~~~~

An assertion with a failing condition stops the program with an ``AssertionError`` carrying the optional message:

.. code-block:: knitscript

   // Validate assumptions
   assert len(Front_Loops) == 0, "Currently holds no loops";
   assert Carrier is None, "No active working carrier set";
   assert (Gauge >= 1) and (Gauge <= 9), "Invalid gauge setting";

With Statements
~~~~~~~~~~~~~~~

``with`` temporarily changes machine state variables and restores them when the block ends:

.. code-block:: knitscript

   // Temporarily change machine settings
   with Racking as 1.0, Carrier as 1:{
      xfer Front_Loops across to back bed;
      in reverse direction:{ knit Loops; }
   }
   // Racking and Sheet automatically restored

📚 Operators
------------

Arithmetic Operators
~~~~~~~~~~~~~~~~~~~~

.. code-block:: knitscript

   a = 5 + 3;      // Addition: 8
   b = 10 - 4;     // Subtraction: 6
   c = 6 * 7;      // Multiplication: 42
   d = 15 / 3;     // Division: 5.0
   e = 17 % 5;     // Modulo: 2
   f = 2 ^ 3;      // Exponentiation: 8

Comparison Operators
~~~~~~~~~~~~~~~~~~~~

.. code-block:: knitscript

   a = 1;
   b = 2;
   assert a != b;
   assert a < b;
   assert a <= b;
   assert not (a > b);
   assert not (a >= b);
   assert a is a;
   assert a in [1, 2, 3];
   assert (a == b) == False;

``==`` tests equality, ``!=`` inequality, ``<``, ``<=``, ``>``, ``>=`` order, ``is`` identity, and ``in`` membership.

Logical Operators
~~~~~~~~~~~~~~~~~

.. code-block:: knitscript

   assert (True and False) == False;
   assert (True or False) == True;
   assert (not True) == False;

Short-Circuit Evaluation
^^^^^^^^^^^^^^^^^^^^^^^^

``and`` and ``or`` follow Python's short-circuit rules: the right-hand operand is only evaluated if the left-hand operand does not already decide the result.

* ``a and b`` returns ``a`` without evaluating ``b`` if ``a`` is falsy (``False``, ``0``, ``None``, ``""``, ``[]``, ...). Otherwise, it returns ``b``.
* ``a or b`` returns ``a`` without evaluating ``b`` if ``a`` is truthy. Otherwise, it returns ``b``.

The skipped operand is never executed, so any function calls or errors in it do not happen.
Like Python, the result is the deciding operand itself, not necessarily a boolean.

.. code-block:: knitscript

   def check_width(w):{
       print "checking";
       return w > 0;
   }

   False and check_width(5);   // check_width is never called
   True or check_width(5);     // check_width is never called
   True and check_width(5);    // Calls check_width and returns its result
   assert (0 and check_width(5)) == 0;   // the falsy left-hand value is returned, not False
   assert (5 or check_width(5)) == 5;    // the truthy left-hand value is returned, not True

   items = [];
   assert len(items) == 0 or items[0] > 0;   // items[0] is only read when items is not empty

Comparison chains short-circuit the same way: in ``a < b < c``, ``c`` is not evaluated if ``a < b`` is false.

Operator Precedence
~~~~~~~~~~~~~~~~~~~

Operators follow Python's order of operations. From loosest to tightest binding:

#. ``or``
#. ``and``
#. ``not``
#. Comparisons: ``==``, ``!=``, ``<``, ``<=``, ``>``, ``>=``, ``is``, ``is not``, ``in``, ``not in``
#. ``+``, ``-`` (left-associative)
#. ``*``, ``/``, ``%`` (same level, left-associative)
#. Unary ``-``
#. ``^`` (exponentiation, right-associative)

Comparisons chain as in Python: ``a < b == c`` means ``a < b and b == c``, and each operand is evaluated once.
Wrapping a comparison in parentheses stops the chaining, so ``(a < b) == c`` compares the boolean result of ``a < b`` to ``c``.

.. code-block:: knitscript

   assert 2 / 4 * 3 == 1.5;      // Same level, evaluated left to right
   assert -2 ^ 2 == -4;          // Exponent binds tighter than unary minus
   assert not 1 in [2];          // Same as not (1 in [2])
   assert 1 < 2 == 2;            // Chained: (1 < 2) and (2 == 2)

🎨 Data Structures
------------------

Lists
~~~~~

.. code-block:: knitscript

   // List creation
   needles = [f1, f2, f3];
   numbers = [1, 2, 3, 4, 5];
   mixed = [1, "hello", True];

   // List operations
   needles.append(f4);
   length = len(Needles);
   first = Needles[0];

   // List comprehensions
   even_nums = [x for x in range(10) if x % 2 == 0];

The ``*`` operator unpacks a list into function arguments:

.. code-block:: knitscript

   sizes = [2, 4, 6];
   biggest = max(*sizes);
   assert biggest == 6;

Dictionaries
~~~~~~~~~~~~~~

.. code-block:: knitscript

   // Dictionary creation
   config = {"width": 20, "height": 30};

   // Dictionary access
   w = config["width"];
   config["new_key"] = "value";

   // Dictionary comprehension
   squares = {x: x^2 for x in range(5)};

🔍 Built-in Functions
---------------------

Python's built-in functions are available in KnitScript:

.. code-block:: knitscript

   // Output and debugging
   print("Hello, Python!"); // Will print to Python console only
   width = 10;
   print f"Width: {width}"; // Will print to python console and into the knitout code.

   // Type checking from Python Standard Library
   type(width);
   len(Needles);

   // Math functions (from Python)
   abs(-5);        // Absolute value: 5
   min(1, 2, 3);   // Minimum: 1
   max(1, 2, 3);   // Maximum: 3
   range(10);      // Range object: 0-9

📖 Syntax Summary
-----------------

.. list-table:: KnitScript Syntax Quick Reference
   :widths: 30 70
   :header-rows: 1

   * - Construct
     - Syntax
   * - Variable
     - ``variable_name = value;``
   * - Global variable
     - ``global variable_name = value;``
   * - Function
     - ``def name(params):{ body }``
   * - If statement
     - ``if condition:{ block } elif condition:{ block } else:{ block }``
   * - For loop
     - ``for var in iterable:{ block }``
   * - While loop
     - ``while condition:{ block }``
   * - Try-catch
     - ``try:{ block } catch Type as var:{ block }``
   * - With statement
     - ``with Variable as value:{ block }``
   * - Import
     - ``import module as alias;``
   * - Carriage pass
     - ``in <direction> direction:{ operations; }``
   * - Transfer
     - ``xfer needles across;`` or ``xfer needles distance to side;``
   * - Drop
     - ``drop needles;``

Next: Explore :doc:`machine_operations` for detailed machine control syntax.
