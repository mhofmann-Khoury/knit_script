Standard Library
================

KnitScript includes a small standard library of reusable knitting patterns.
Import a module by name with ``import`` (see :doc:`language_reference`) and call its functions with the module name as a prefix.

.. code-block:: knitscript

   import cast_ons;
   import stockinette;
   Carrier = c1;
   cast_ons.alt_tuck_cast_on(10);
   stockinette.stst(5);

🧶 cast_ons
-----------

``alt_tuck_cast_on(w, is_front=True, first_needle=0, co_dir=Leftward, tuck_lines=2, knit_lines=2, release=True)``
   Alternating tuck cast-on of ``w`` needles on the front (or back) bed, followed by ``knit_lines`` rounds of knitting.
   The yarn hook is released if ``release`` is true.

``alt_tuck_needle_set(co_needles, co_dir=Leftward)``
   Alternating tuck cast-on over the given needles.

``all_needle_cast_on(w, first_needle=0, tuck_lines=2, knit_lines=1, cross=True)``
   Cast-on of ``w`` loops on both beds that is ready for all-needle knitting.

``all_needle_wasted_cast_on(w, waste_yarn, thread_yarn, waste_size=10, first_needle=0)``
   All-needle cast-on that is worked in waste yarn and then threaded with the working yarn.

.. code-block:: knitscript

   import cast_ons;
   Carrier = c1;
   cast_ons.alt_tuck_cast_on(10);
   cast_ons.alt_tuck_needle_set(Front_Needles[0:10]);

.. code-block:: knitscript

   import cast_ons;
   Carrier = c1;
   cast_ons.all_needle_cast_on(10);

🧵 stockinette
--------------

``stst(rows, stst_loops=None, start_dir=None)``
   Knits ``rows`` rows of stockinette over ``stst_loops`` (default: ``Front_Loops``).
   The first row runs in ``start_dir`` (default: ``reverse``).

``reverse_stst(rows, start_dir=None)``
   Knits ``rows`` rows of reverse stockinette on ``Back_Loops``.

``all_needle_stst(rows, start_dir=None)``
   Knits ``rows`` rows over all ``Loops`` for all-needle structures.

🪢 bind_offs
------------

``chain_bind_off(loops_to_bo, bo_direction, extra_knits=1, hold=True)``
   Chain bind-off of ``loops_to_bo`` in ``bo_direction``.
   If ``hold`` is true, the last loops are left held on the machine.

.. code-block:: knitscript

   import cast_ons;
   import bind_offs;
   Carrier = c1;
   cast_ons.alt_tuck_cast_on(10);
   bind_offs.chain_bind_off(Front_Loops, Leftward);

📍 needles
----------

``needle(is_front, index)``
   Creates a needle on the front (``True``) or back bed at ``index``.

``direction_sorted_needles(needles, direction=Rightward, racking=0.0)``
   Returns a new list of needles sorted into the order a carriage pass in ``direction`` would reach them.

``loops_to_current_needles(machine_state)`` and ``loops_to_current_sliders(machine_state)``
   Python helpers that map the loops on the machine to the needles or sliders that hold them.

.. code-block:: knitscript

   import needles;
   ordered = needles.direction_sorted_needles([f1, f3, f2], direction=Leftward);
   assert ordered[0].position == 3;

🎨 carriers
-----------

``carrier(machine_state, carrier_id)`` and ``cut_active_carriers(machine_state)``
   Python helpers to look up a yarn carrier on the virtual machine and to outhook every active carrier.

The full signatures and docstrings are in the :doc:`API reference <api/knit_script>`.
