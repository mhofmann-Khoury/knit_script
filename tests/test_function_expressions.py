from unittest import TestCase

from knitout_interpreter.knitout_operations.needle_instructions import Tuck_Instruction
from resources.interpret_test_ks import count_lines, interpret_test_ks


class TestFunctions(TestCase):
    def test_simple_function(self):
        program = r"""
        def f():{
            in Leftward direction:{
                tuck Front_Needles[0:4];
            }
            releasehook;
        }
        with Carrier as c1:{ assert f() is None;}
        """
        klines, _, __ = interpret_test_ks(program)
        self.assertEqual(count_lines(klines, include_types={Tuck_Instruction}), 4)

    def test_parameter_function(self):
        program = r"""
                def f(w):{
                    in Leftward direction:{
                        tuck Front_Needles[0:w];
                    }
                    releasehook;
                }
                with Carrier as c1:{ f(4);}
                """
        klines, _, __ = interpret_test_ks(program)
        self.assertEqual(count_lines(klines, include_types={Tuck_Instruction}), 4)

    def test_default_parameter_function(self):
        program = r"""
                def f(w=4):{
                    in Leftward direction:{
                        tuck Front_Needles[0:w];
                    }
                    releasehook;
                }
                with Carrier as c1:{
                    f();
                    f(6);
                }
                """
        klines, _, __ = interpret_test_ks(program)
        self.assertEqual(count_lines(klines, include_types={Tuck_Instruction}), 10)

    def test_multiple_parameter_function(self):
        program = r"""
                def f(w,h):{
                    in Leftward direction:{
                        tuck Front_Needles[0:w];
                    }
                    for _ in range(1, h):{
                        in reverse direction:{
                            tuck Front_Needles[0:w];
                        }
                        releasehook;
                    }
                }
                with Carrier as c1:{ f(2,2);}
                """
        klines, _, __ = interpret_test_ks(program)
        self.assertEqual(count_lines(klines, include_types={Tuck_Instruction}), 4)

    def test_function_parameter_scope(self):
        program = r"""
        p = "dog";
        assert p== "dog", f"before define f: {p}";
        def f():{
            p = "cat";
            assert p=="cat", f"in f: {p}";
        }
        assert p=="dog", f"after define f: {p}";
        f();
        assert p == "dog",  f"after f: {p}";
        """
        interpret_test_ks(program)

    def test_function_def_parameter_scope_clears(self):
        program = r"""
        def f():{
            p = "cat";
            assert p=="cat", f"in f: {p}";
        }
        print f"{p} should raise Name error";
        """
        with self.assertRaises(NameError):
            interpret_test_ks(program)

    def test_function_parameter_scope_clears(self):
        program = r"""
        def f():{
            p = "cat";
            assert p=="cat", f"in f: {p}";
        }
        f();
        print f"{p} should raise Name error";
        """
        with self.assertRaises(NameError):
            interpret_test_ks(program)

    def test_function_returns(self):
        program = r"""
        def f():{
            in Leftward direction:{
                tuck Front_Needles[0:4];
            }
            releasehook;
            return Front_Needles[5];
        }
        with Carrier as c1:{ assert f()== f5;}
        """
        klines, _, __ = interpret_test_ks(program)
        self.assertEqual(count_lines(klines, include_types={Tuck_Instruction}), 4)

    def test_if_returns(self):
        program = r"""
        def is_two(n):{
           if n == 2: {
               return True;
           }
           return False;
        }
        assert not is_two(1), "Returns from else branch";
        assert is_two(2), "Completes true branch";
        assert True, "Completes execution" ;
        """
        interpret_test_ks(program, print_k_lines=False)

    def test_if_else_returns(self):
        program = r"""
        def is_two(n):{
           if n == 2: {
               return True;
           }
           else: {
                return False;
           }
        }
        assert not is_two(1), "Returns from else branch";
        assert is_two(2), "Completes true branch";
        assert True, "Completes execution" ;
        """
        interpret_test_ks(program, print_k_lines=False)

    def test_stop_on_return(self):
        program = r"""
        def is_two(n): {
            result = False;
            if n == 2: {
                result = True;
            }
            return result;
            assert False, "No code should be reached after return statement";
        }
        assert is_two(2);
        """
        interpret_test_ks(program, print_k_lines=False)