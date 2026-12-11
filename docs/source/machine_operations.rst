Machine Operations
==================

Detailed guide to machine control operations in KnitScript.

🧶 Basic Stitching Operations
-----------------------------

Needle operations (``knit``, ``tuck``, ``miss``, and ``split``) are written inside a directed carriage pass, ``in <direction> direction:{ ... }``.
The operations in the block are sorted into the order of the direction, regardless of the order of the needle list.

Knitting
~~~~~~~~

The ``knit`` operation creates new loops and stitches them through old ones on the specified needle:

.. code-block:: knitscript

   Carrier = c1;
   // Knit all loops on Front bed
   in Rightward direction:{ knit Front_Loops; }

   // Knit specific needles
   in Leftward direction:{ knit Front_Needles[0:10]; }

   // Knit all loops regardless of bed
   in reverse direction:{ knit Loops; }
   releasehook;

Tucking
~~~~~~~

The ``tuck`` operation creates new loops while keeping old ones on the specified needle:

.. code-block:: knitscript

   Carrier = c1;
   width = 5;
   // Alternating tuck cast-on
   in Leftward direction:{
       tuck Front_Needles[0:width:2];  // Even needles
   }
   in Rightward direction:{
       tuck Front_Needles[1:width:2];  // Odd needles
   }
   releasehook;

Missing
~~~~~~~

The ``miss`` operation moves the carrier past needles without forming loops:

.. code-block:: knitscript

   // Miss needles to position carrier
   Carrier = c1;
   in Rightward direction:{
       miss Front_Needles[5:15];
   }
   releasehook;

Splitting
~~~~~~~~~

The ``split`` operation creates a new loop on one needle while moving the existing loops to the opposite bed:

.. code-block:: knitscript

   Carrier = c1;
   in Leftward direction:{
       split Front_Needles[5:10];  // Splits loops and creates new ones on the opposite position
   }
   releasehook;

🔄 Transfer Operations
----------------------

Transfers do not use a carrier and are not wrapped in a directed carriage pass.

Across-Bed Transfers
~~~~~~~~~~~~~~~~~~~~

Transfer loops directly between the front and back beds:

.. code-block:: knitscript

   // Transfer all front loops to Back bed
   xfer Front_Loops across to Back bed;

   // Transfer specific needles
   xfer Front_Needles[0:10] across to Back bed;

   // Transfer to Front bed
   xfer Back_Loops across to Front bed;

   // Transfer all loops only to Back bed. Back bed loops stay in place
   xfer Loops across to Back bed;

Offset Transfers
~~~~~~~~~~~~~~~~

Transfer with a horizontal offset. The racking is set automatically for the transfer:

.. code-block:: knitscript

   // Transfer 2 needles to the Right
   xfer Front_Needles[0:8] 2 to Right to Back bed;

   // Transfer 1 needle to the Left
   xfer Back_Needles[10:20] 1 to Left to Front bed;

   // Variable offset
   offset = 3;
   xfer Front_Loops offset to Right to Back bed;

Slider Transfers
~~~~~~~~~~~~~~~~

Transfer to slider needles for temporary holding.
``Last_Pass`` holds a dictionary from the starting needles to the needles they moved to:

.. code-block:: knitscript

   // Transfer to sliders
   xfer Front_Needles[1:5] across sliders;

   // Transfer loops moved to sliders back to Front bed.
   xfer Last_Pass.values() across to Front bed;

🗑️ Drop Operations
------------------

Remove loops from needles:

.. code-block:: knitscript

   // Drop specific needles
   drop Front_Needles[0:5];

   // Drop all loops on a bed
   drop Front_Loops;
   drop Back_Loops;

   // Drop everything
   drop Loops;

🎨 Carrier Management
---------------------

Setting the Active Carrier
~~~~~~~~~~~~~~~~~~~~~~~~~~

Assigning the ``Carrier`` variable declares which carrier (or set of carriers) later operations use.
Carriers are inhooked automatically when first used, so no explicit inhook is needed.

.. code-block:: knitscript

   // Single carrier
   Carrier = c1;

   // Multiple carriers for platting
   Carrier = [c1, c2];

   // Using with statement for scoped carrier work
   with Carrier as c2:{
       in Leftward direction:{ tuck Front_Needles[0:10]; }
   }
   releasehook;

Carrier Operations
~~~~~~~~~~~~~~~~~~

Carriers must be released from the yarn-inserting hook manually:

.. code-block:: knitscript

   // Cut carriers (outhook)
   cut c1;              // Cut specific carrier
   cut [c1, c2];        // Cut multiple carriers
   cut Carrier;         // Cut current working carrier

   // Release yarn hook
   releasehook;         // Release current hooked carrier. If no yarn is hooked, this is a safe no-op.

``remove`` takes a carrier off the needle bed without cutting its yarn, so it can be brought back later:

.. code-block:: knitscript

   Carrier = c1;
   in Leftward direction:{ tuck Front_Needles[0:4]; }
   releasehook;
   // Temporarily remove a carrier without cutting its yarn
   remove c1;

🎯 Direction Control
--------------------

Direction Keywords
~~~~~~~~~~~~~~~~~~

.. code-block:: knitscript

   Carrier = c1;
   // Explicit directions
   in Rightward direction:{ knit Loops; }
   in Leftward direction:{ knit Loops; }

   // Contextual directions
   in reverse direction:{ knit Loops; }    // Opposite of last directed carriage pass (ignores xfer passes)
   in current direction:{ knit Loops; }    // Same as last directed carriage pass (ignores xfer passes)

   //Preserve a direction in a variable
   var_dir = current;
   with Carrier as c1:{
       in Leftward direction: {knit Front_Loops;}
   }
   with Carrier as c2:{
       in var_dir direction: {knit Back_Loops;}
   }

``Increasing`` and ``Decreasing`` are aliases of ``Rightward`` and ``Leftward``:

.. code-block:: knitscript

   Carrier = c1;
   in Decreasing direction:{ tuck Front_Needles[0:4]; }  // Decreasing is Leftward
   releasehook;
   in Increasing direction:{ knit Loops; }               // Increasing is Rightward

📐 Racking and Positioning
--------------------------

Racking Control
~~~~~~~~~~~~~~~

The ``Racking`` variable sets the alignment of the beds:

.. code-block:: knitscript

   Racking = 0.0;    // Aligned beds. This is the default racking
   Racking = 1.0;    // Front bed 1 needle Right
   Racking = -2.0;   // Front bed 2 needles Left

Transfers set the racking they need on their own, so ``Racking`` is mostly useful with ``with``:

.. code-block:: knitscript

   // Temporarily change machine settings
   with Racking as 1.0, Carrier as 1:{
      xfer Front_Loops across to back bed;
      in reverse direction:{ knit Loops; }
   }
   // Racking and Sheet automatically restored

All-Needle Operations
~~~~~~~~~~~~~~~~~~~~~

If operations require all-needle racking, KnitScript automatically adjusts the racking for that carriage pass:

.. code-block:: knitscript

   Carrier = c1;
   // Operations that might need all-needle racking
   in Leftward direction:{
      knit Front_Needles[10];
      knit Back_Needles[10];  // Same position - needs all-needle
   }

📊 Multi-Sheet Operations
-------------------------

Use gauge and sheets to independently knit structures with multiple layers.
A common example is knitting a tube at half gauge, so that knit-purl patterns such as ribbing can be worked without tracking transfers.

Setting the gauge determines the number of working sheets.
Each sheet works on needle slots spaced by the gauge.

Gauge Configuration
~~~~~~~~~~~~~~~~~~~

.. code-block:: knitscript

   // Set number of sheets
   Gauge = 2;    // 2 sheets (a.k.a., half-gauge)

   // Sheet selection
   Sheet = 0;    // First sheet knit on even needle slots
   Sheet = 1;    // Second sheet knit on odd needle slots

Sheet-Scoped Operations
~~~~~~~~~~~~~~~~~~~~~~~

Needle sets such as ``Front_Needles`` are localized to the working sheet:

.. code-block:: knitscript

   width = 6;
   height = 4;
   with Carrier as c1, Gauge as 2:{
     with Sheet as s0:{
       in Leftward direction:{
         tuck Front_Needles[0:width:2];
         tuck Back_Needles[1:width:2];
       }
       releasehook;
     }
     with Sheet as s1:{
       in reverse direction:{
         tuck Front_Needles[0:width:2];
         tuck Back_Needles[1:width:2];
       }
     }
     for row in range(height):{
       with Sheet as s0:{
         in reverse direction:{ knit Loops; }
       }
       with Sheet as s1:{
         in reverse direction:{ knit Loops; }
       }
     }
   }

Layer Management
~~~~~~~~~~~~~~~~

Control the layering order of sheets:

.. code-block:: knitscript

   Gauge = 2;
   Sheet = 0;
   // Push needles to different layers
   push Front_Needles[0:10] to Front;    // Bring to first 10 needle slots of this sheet to the front of the sheet layers.
   push Front_Needles[10:20] to Back;    // Send the next 10 needle slots of this sheet to the back of the sheet layers.

   Gauge = 3;
   Sheet = 0;
   // Push by distance
   push Front_Needles[5:15] 1 Backward;  // Move 1 layers backward (to be in the center at these layers
   Sheet = 2;
   push Back_Needles[0:5] 2 Forward;   // Move 2 layers forward to be in front of all other sheets.

   // Swap layer positions
   swap Front_Needles[0:5] with layer 2; // Set to be 2nd layer over these needle slots.
   swap Front_Needles[10:15] with sheet s1; // Set to trade the layer of sheet 1 at these slots.

🛠️ Machine Control
------------------

Pause Operations
~~~~~~~~~~~~~~~~

.. code-block:: knitscript

   // Pause for manual intervention
   pause;

   // Pause with context
   print "Please check tension";
   pause;
   print "Continuing pattern...";

📋 Operation Reference
----------------------

.. list-table:: KnitScript Machine Operations
   :widths: 20 30 50
   :header-rows: 1

   * - Operation
     - Syntax
     - Description
   * - Knit
     - ``knit needles;``
     - Form new loops, consume old ones
   * - Tuck
     - ``tuck needles;``
     - Form new loops, keep old ones
   * - Miss
     - ``miss needles;``
     - Move carrier without forming loops
   * - Split
     - ``split needles;``
     - Create loop and move existing loops to the opposite bed
   * - Transfer
     - ``xfer needles across;`` or ``xfer needles offset to Left|Right;``, optionally followed by ``to Front|Back bed`` or ``sliders``
     - Move loops between needles
   * - Drop
     - ``drop needles;``
     - Remove loops from needles
   * - Cut
     - ``cut carriers;``
     - Outhook and cut carriers
   * - Remove
     - ``remove carriers;``
     - Take carriers off the bed without cutting
   * - Release
     - ``releasehook;``
     - Release yarn inserting hook
   * - Push
     - ``push needles to Front|Back;`` or ``push needles n Forward|Backward;``
     - Move sheet layers at needle slots
   * - Swap
     - ``swap needles with layer n;`` or ``swap needles with sheet s;``
     - Swap layers at needle slots
   * - Pause
     - ``pause;``
     - Stop machine execution
