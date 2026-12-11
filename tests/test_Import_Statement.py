from unittest import TestCase

from knitout_interpreter.knitout_operations.needle_instructions import Tuck_Instruction
from resources.interpret_test_ks import count_lines, interpret_test_ks, interpret_test_ks_with_return
from resources.load_test_resources import load_test_resource


class Test_Imports(TestCase):
    def test_import_python(self):
        program = r"""
        import random;
        return random.random();
        """
        _, __, ___, return_value = interpret_test_ks_with_return(program, print_k_lines=False)
        self.assertTrue(isinstance(return_value, float))

    def test_import_ks_in_std_library(self):
        program = r"""
        import cast_ons;
        Carrier = c1;
        cast_ons.alt_tuck_cast_on(5, knit_lines =1, tuck_lines=1);
        """
        klines, _, __ = interpret_test_ks(program)
        assert count_lines(klines, include_types={Tuck_Instruction}) == 5

    def test_import_python_in_std_library(self):
        program = r"""
        import needles;
        return needles.direction_sorted_needles([f1,f3,f2], direction=Leftward);
        """
        _, __, ___, return_value = interpret_test_ks_with_return(program, print_k_lines=False)
        self.assertTrue(isinstance(return_value, list))
        self.assertEqual(3, len(return_value))
        self.assertEqual(3, return_value[0].position)
        self.assertEqual(2, return_value[1].position)
        self.assertEqual(1, return_value[2].position)

    def test_import_local_ks_module(self):
        program = load_test_resource("imports_ks.ks")
        interpret_test_ks(program, pattern_is_filename=True, print_k_lines=False)

    def _run_resource(self, name: str) -> None:
        interpret_test_ks(load_test_resource(name), pattern_is_filename=True, print_k_lines=False)

    def test_nested_helper_import(self):
        self._run_resource("call_imported_helper.ks")

    def test_import_alias(self):
        self._run_resource("import_alias.ks")

    def test_import_alias_does_not_bind_original_name(self):
        with self.assertRaises(NameError):
            self._run_resource("import_alias_original_unbound.ks")

    def test_import_does_not_leak_module_names_into_importer(self):
        with self.assertRaises(NameError):
            self._run_resource("module_names_do_not_leak.ks")

    def test_imported_function_prefers_module_name_over_caller_name(self):
        self._run_resource("helper_shadowed_by_caller.ks")

    def test_imported_function_uses_module_globals(self):
        self._run_resource("module_state_uses_module_globals.ks")

    def test_module_variable_attribute_access(self):
        self._run_resource("module_attribute_access.ks")

    def test_transitive_import(self):
        self._run_resource("transitive_import.ks")

    def test_transitive_import_not_visible_to_importer(self):
        with self.assertRaises(NameError):
            self._run_resource("transitive_import_not_visible.ks")

    def test_import_inside_function_is_local(self):
        with self.assertRaises(NameError):
            self._run_resource("import_inside_function.ks")

    def test_imported_function_cannot_see_caller_locals(self):
        with self.assertRaises(NameError):
            self._run_resource("caller_locals_hidden_from_module.ks")

    def test_import_missing_module_raises_import_error(self):
        with self.assertRaises(ImportError):
            interpret_test_ks("import no_such_module_xyz;")

    def test_import_python_with_alias(self):
        program = r"""
        import random as rnd;
        return rnd.random();
        """
        *_, return_value = interpret_test_ks_with_return(program, print_k_lines=False)
        self.assertIsInstance(return_value, float)

    def test_import_python_alias_does_not_bind_original_name(self):
        program = r"""
        import random as rnd;
        return random.random();
        """
        with self.assertRaises(NameError):
            interpret_test_ks_with_return(program, print_k_lines=False)

    def test_import_prefers_python_to_local(self):
        program = load_test_resource("prefer_python_import.ks")
        interpret_test_ks(program, pattern_is_filename=True, print_k_lines=False)

    def test_forwarding_arguments_to_function_parameter_from_imported_module(self):
        """Arguments computed in an imported function are evaluated in that function's scope, even when the callee reuses the parameter names (GitHub issue on helper-function arguments)."""
        self._run_resource("issue_forward_arguments.ks")

    def test_forwarding_arguments_positional_from_imported_module(self):
        self._run_resource("issue_forward_arguments_positional.ks")

    def test_forwarding_arguments_with_intermediate_variable_from_imported_module(self):
        self._run_resource("issue_forward_arguments_intermediate.ks")

    def test_forwarding_arguments_to_function_parameter_in_same_file(self):
        self._run_resource("issue_forward_arguments_same_file.ks")
