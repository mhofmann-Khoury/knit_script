from unittest import TestCase

from knitout_interpreter.knitout_operations.Rack_Instruction import Rack_Instruction

from resources.interpret_test_ks import interpret_test_ks, count_lines
from resources.load_test_resources import load_test_resource


class Test_all_needle_racking(TestCase):
    def test_all_needle_drop(self):
        program = load_test_resource("all_needle_drop.ks")
        klines, _, __ = interpret_test_ks(
            program,
            pattern_is_filename=True,
            print_k_lines=False
        )
        rack_count = count_lines(klines, include_types={Rack_Instruction})
        self.assertEqual(rack_count, 4)
