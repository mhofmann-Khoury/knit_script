from unittest import TestCase

from resources.interpret_test_ks import interpret_test_ks

from knit_script.knit_script_interpreter.knitscript_logging.knitscript_logger import Knit_Script_Logger


class Test_Order_Ops(TestCase):
    def test_logical_and(self):
        program = rf"""assert {False and 1 % 2 == 0} == (False and 1%2==0);"""
        interpret_test_ks(program, info_logger=Knit_Script_Logger(), print_k_lines=False)
        program = rf"""assert {False and 1 % 2 == 0} == (False and 1 % 2 == 0);"""
        interpret_test_ks(program, info_logger=Knit_Script_Logger(), print_k_lines=False)
        program = rf"""assert not (False and 1 % 2 == 0);"""
        interpret_test_ks(program, info_logger=Knit_Script_Logger(), print_k_lines=False)
        program = rf"""assert {(False == False) and (1 % 2 == 0)} == (False == False and 1 % 2 == 0);"""
        interpret_test_ks(program, info_logger=Knit_Script_Logger(), print_k_lines=False)

    def test_division_distribution(self):
        program = r"""assert 3*2/4 == 2/4*3;"""
        interpret_test_ks(program, print_k_lines=False)
        program = rf"""assert 3*2/4 == {3 * 2 / 4};"""
        interpret_test_ks(program, print_k_lines=False)
        program = rf"""assert 2/4*3 == {2 / 4 * 3};"""
        interpret_test_ks(program, print_k_lines=False)

    def test_boolean_less_than(self):
        program = rf"""assert {10 < (10 / 2) - 3} == (10 < (10 / 2) - 3);"""
        interpret_test_ks(program, print_k_lines=False)
        program = rf"""assert {10 < (10 / 2) - 3} == (10 < (10 / 2) - 3);"""
        interpret_test_ks(program, print_k_lines=False)
        program = rf"""assert {1 < (10 / 2) - 3} == (1 < (10 / 2) - 3);"""
        interpret_test_ks(program, print_k_lines=False)
        program = rf"""assert {1 < (10 / 2) - 3} == (1 < (10 / 2) - 3);"""
        interpret_test_ks(program, print_k_lines=False)
        program = rf"""assert isinstance(10 < (10 / 2) - 3, bool);"""
        interpret_test_ks(program, print_k_lines=False)
        program = rf"""assert isinstance((10 < (10 / 2) - 3), bool);"""
        interpret_test_ks(program, print_k_lines=False)

    def test_against_python(self):
        """Each expression must evaluate in KnitScript exactly as it does in Python (``^`` is exponentiation)."""
        expressions = [
            "3*2/4",
            "2/4*3",
            "8/2/2",
            "8 / 2 * 2",
            "2*3%4",
            "7%4*3",
            "7%4/2",
            "10 % 4 * 2 / 4",
            "10-2-3",
            "10-2+3",
            "2 + 3 * 4 - 1",
            "(2+3)*4",
            "2**3**2",
            "2*3**2",
            "-2**2",
            "(-2)**2",
            "2*-3",
            "5 - -3",
            "-3 + 5",
            "--3",
            "not True == False",
            "not 1 == 2 and False",
            "not False and False",
            "not not True",
            "not 1 in [2]",
            "not 1 not in [2]",
            "True or False and False",
            "False and True or True",
            "True or True and False",
            "not True or True",
            "1 + 2 in [3]",
            "1 < 2 == True",
            "1 < 2 < 3",
            "3 > 2 > 2",
            "2 < 3 == 3 > 1",
            "1 in [1] == True",
            "1 < 2 <= 2 != 3",
            "(1 < 2) == True",
            "(1 < 2 < 3) == True",
            "1 == 1 == True",
            "True is not False == True",
            "None is not None != 4",
            "1 < 2 and 2 < 3",
            "1 + 1 == 2 and 2 * 2 == 4 or False",
            "2 + 3 * 4 ** 2 / 8 % 5",
        ]
        for expression in expressions:
            with self.subTest(expression=expression):
                expected = eval(expression)
                program = f"assert ({expression.replace('**', '^')}) == ({expected!r});"
                interpret_test_ks(program, print_k_lines=False)

    # A function that fails an assertion when called: any program that calls it has evaluated an operand that should have been skipped.
    _BOOM = "def boom():{ assert False, \"short-circuited operand was evaluated\"; return True; }\n"

    def test_and_short_circuits_on_falsy_lhs(self):
        for falsy in ["False", "0", "None", '""', "[]"]:
            with self.subTest(lhs=falsy):
                interpret_test_ks(f"{self._BOOM}assert not ({falsy} and boom());", print_k_lines=False)

    def test_or_short_circuits_on_truthy_lhs(self):
        for truthy in ["True", "1", '"a"', "[0]"]:
            with self.subTest(lhs=truthy):
                interpret_test_ks(f"{self._BOOM}assert ({truthy} or boom());", print_k_lines=False)

    def test_short_circuit_returns_lhs_value(self):
        """As in Python, the skipped operation evaluates to the lhs operand itself, not a boolean."""
        interpret_test_ks(f"{self._BOOM}assert (0 and boom()) == 0;", print_k_lines=False)
        interpret_test_ks(f"{self._BOOM}assert (None and boom()) is None;", print_k_lines=False)
        interpret_test_ks(f"{self._BOOM}assert (5 or boom()) == 5;", print_k_lines=False)
        interpret_test_ks(f"{self._BOOM}assert ([1] or boom()) == [1];", print_k_lines=False)

    def test_no_short_circuit_evaluates_rhs(self):
        """The rhs must still be evaluated (and so raise) when the lhs does not decide the result."""
        for program in ["True and boom()", "1 and boom()", "False or boom()", "0 or boom()", "None or boom()"]:
            with self.subTest(program=program), self.assertRaises(AssertionError):
                interpret_test_ks(f"{self._BOOM}x = {program};", print_k_lines=False)

    def test_no_short_circuit_returns_rhs_value(self):
        interpret_test_ks("assert (True and 7) == 7;", print_k_lines=False)
        interpret_test_ks("assert (0 or 7) == 7;", print_k_lines=False)
        interpret_test_ks("assert (1 and 0) == 0;", print_k_lines=False)

    def test_short_circuit_in_compound_expressions(self):
        interpret_test_ks(f"{self._BOOM}assert (False and boom()) or True;", print_k_lines=False)
        interpret_test_ks(f"{self._BOOM}assert True or boom() and boom();", print_k_lines=False)
        interpret_test_ks(f"{self._BOOM}assert not (False and boom() and boom());", print_k_lines=False)
        interpret_test_ks(f"{self._BOOM}assert (1 == 2 and boom()) == False;", print_k_lines=False)
        interpret_test_ks(f"{self._BOOM}assert not (2 < 1 < boom());", print_k_lines=False)

