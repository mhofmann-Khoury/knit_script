"""Expressions with operators between left and right hand side.

This module provides classes for handling binary operator expressions in knit script programs.
It includes the Operator enumeration that defines available operators and their behavior, and the Operator_Expression class that evaluates binary operations between two expressions.
"""

from __future__ import annotations

from collections.abc import Sequence
from enum import Enum
from typing import Any

from parglare.parser import LRStackNode

from knit_script.knit_script_interpreter.expressions.expressions import Expression
from knit_script.knit_script_interpreter.knit_script_context import Knit_Script_Context

_COMPARISON_OPERATORS: frozenset[str] = frozenset({"<", "<=", ">", ">=", "==", "!=", "is", "in"})


class Operator(Enum):
    """Enumeration of different standard operators.

    The Operator enumeration defines all the binary operators supported in knit script expressions.
    It includes arithmetic operators, comparison operators, logical operators, and membership operators, following Python's operator conventions and behavior.

    Each operator enum value provides both the string representation and the operation implementation, ensuring consistent behavior across all operator expressions.
    """

    Add = "+"
    Sub = "-"
    Div = "/"
    Mod = "%"
    Mul = "*"
    Exp = "^"
    LT = "<"
    LTE = "<="
    GT = ">"
    GTE = ">="
    Equal = "=="
    NE = "!="
    Is = "is"
    In = "in"
    And = "and"
    Or = "or"

    @staticmethod
    def get_op(op_str: str) -> Operator:
        """Get the enumerated operator value from string.

        Args:
            op_str (str): String representation of the operator.

        Returns:
            Operator: The corresponding operator enumeration value.
        """
        return Operator(op_str)

    @staticmethod
    def op_str_is_comparison(op_str: str) -> bool:
        """
        Args:
            op_str (str): String representation of the operator.

        Returns:
            bool: True if the operator string represents a comparison operator, False otherwise.
        """
        return op_str in _COMPARISON_OPERATORS

    @property
    def is_comparison(self) -> bool:
        """
        Returns:
            bool: True if this operator is a comparison operator, False otherwise.
        """
        return self.value in _COMPARISON_OPERATORS

    def operate(self, lhs: Any, rhs: Any) -> Any:
        """Execute the operation on the left and right operands.

        Performs the operation represented by this operator enum value on the provided operands, following Python's standard operator behavior and type coercion rules.

        Args:
            lhs (Any): Left-hand side operand (first value).
            rhs (Any): Right-hand side operand (second value).

        Returns:
            Any: Result of applying this operation to lhs and rhs, with return type depending on the operator and operand types.

        Note:
            Arithmetic operators return numeric results, comparison operators return booleans, logical operators follow Python's short-circuit evaluation, and membership operators return booleans.
        """
        if self is Operator.Add:
            return lhs + rhs
        elif self is Operator.Sub:
            return lhs - rhs
        elif self is Operator.Div:
            return lhs / rhs
        elif self is Operator.Mod:
            return lhs % rhs
        elif self is Operator.Mul:
            return lhs * rhs
        elif self is Operator.Exp:
            return lhs**rhs
        elif self is Operator.LT:
            return lhs < rhs
        elif self is Operator.LTE:
            return lhs <= rhs
        elif self is Operator.GT:
            return lhs > rhs
        elif self is Operator.GTE:
            return lhs >= rhs
        elif self is Operator.Equal:
            return lhs == rhs
        elif self is Operator.NE:
            return lhs != rhs
        elif self is Operator.Is:
            return lhs is rhs
        elif self is Operator.In:
            return lhs in rhs
        elif self is Operator.And:
            return lhs and rhs
        elif self is Operator.Or:
            return lhs or rhs


class Operator_Expression(Expression):
    """Expression for managing operations between two expressions.

    The Operator_Expression class handles binary operator expressions in knit script programs.
    It takes two operand expressions and an operator, evaluates the operands in the current context, and applies the specified operation to produce a result.

    This expression type is fundamental to knit script programs, enabling arithmetic calculations, logical operations, comparisons, and other binary operations between any types of expressions.

    Attributes:
        lhs (Expression): The left-hand side expression operand.
        op_str (str): The string representation of the operator.
        rhs (Expression): The right-hand side expression operand.
        negated (bool): If True, the boolean negation of the operation is returned (used for "is not" and "not in").
    """

    def __init__(self, parser_node: LRStackNode, lhs: Expression, op_str: str, rhs: Expression, negated: bool = False) -> None:
        """Initialize the Operator_Expression.

        Args:
            parser_node (LRStackNode): The parser node from the parse tree.
            lhs (Expression): Left-hand side expression operand.
            op_str (str): String representation of the operator to apply.
            rhs (Expression): Right-hand side expression operand.
            negated (bool, optional): If True, the result of the operation is logically negated, as in "is not" and "not in". Defaults to False.
        """
        super().__init__(parser_node)
        self.negated: bool = negated
        self.rhs: Expression = rhs
        self.op_str: str = op_str
        self.lhs: Expression = lhs

    @property
    def operator(self) -> Operator:
        """
        Returns:
            Operator: The operator corresponding to this expression's op string.
        """
        return Operator.get_op(self.op_str)

    def evaluate(self, context: Knit_Script_Context) -> Any:
        """Evaluate the expression to perform the binary operation.

        Evaluates both operand expressions in the current context, retrieves the corresponding operator, and applies the operation to the evaluated operands.

        Args:
            context (Knit_Script_Context): The current context of the knit_script_interpreter.

        Returns:
            Any: The result of applying the operator to the evaluated operands, with type depending on the operator and operand types.
        """
        first_num = self.lhs.evaluate(context)
        if self.operator is Operator.And and not first_num or self.operator is Operator.Or and first_num:  # don't proceed to second operation if first is false, and it's an AND condition
            return first_num
        second_num = self.rhs.evaluate(context)
        result = self.operator.operate(first_num, second_num)
        return (not result) if self.negated else result

    @property
    def is_comparison(self) -> bool:
        """
        Returns:
            bool: True if this operation is a comparison (<, <=, >, >=, ==, !=, is, in) that may participate in a Python-style comparison chain.
        """
        return self.operator.is_comparison


class Chained_Comparison_Expression(Expression):
    """Expression for chained comparisons that follow Python semantics.

    A chain such as ``a < b == c`` is evaluated as ``a < b and b == c`` where each operand is evaluated at most once, from left to right, and evaluation stops at the first comparison that is false.

    Attributes:
        _operands (list[Expression]): The operands of the chain in source order.
        _comparisons (list[tuple[str, bool]]): The operator string and negation flag between each adjacent pair of operands.
    """

    def __init__(self, parser_node: LRStackNode, operands: Sequence[Expression], comparisons: Sequence[tuple[str, bool]]) -> None:
        """Initialize the Chained_Comparison_Expression.

        Args:
            parser_node (LRStackNode): The parser node from the parse tree.
            operands (Sequence[Expression]): The operands of the chain in source order. Must have exactly one more element than comparisons.
            comparisons (Sequence[tuple[str, bool]]): The operator string and negation flag between each adjacent pair of operands.
        """
        super().__init__(parser_node)
        assert len(operands) == len(comparisons) + 1, "A comparison chain needs one more operand than comparison"
        self._operands: list[Expression] = list(operands)
        self._comparisons: list[tuple[str, bool]] = list(comparisons)

    @staticmethod
    def extend(parser_node: LRStackNode, chain: Operator_Expression | Chained_Comparison_Expression, op_str: str, negated: bool, rhs: Expression) -> Chained_Comparison_Expression:
        """Create a chain by appending one more comparison to an existing comparison.

        Args:
            parser_node (LRStackNode): The parser node from the parse tree.
            chain (Operator_Expression | Chained_Comparison_Expression): The existing comparison to extend.
            op_str (str): The comparison operator to append.
            negated (bool): True if the appended comparison is negated ("is not", "not in").
            rhs (Expression): The new right-most operand.

        Returns:
            Chained_Comparison_Expression: The extended comparison chain.
        """
        if isinstance(chain, Chained_Comparison_Expression):
            return Chained_Comparison_Expression(parser_node, [*chain._operands, rhs], [*chain._comparisons, (op_str, negated)])
        return Chained_Comparison_Expression(parser_node, [chain.lhs, chain.rhs, rhs], [(chain.op_str, chain.negated), (op_str, negated)])

    def evaluate(self, context: Knit_Script_Context) -> Any:
        """Evaluate the chain left to right, stopping at the first false comparison.

        Args:
            context (Knit_Script_Context): The current context of the knit_script_interpreter.

        Returns:
            Any: The result of the first false comparison, or the result of the last comparison if all are true.
        """
        left = self._operands[0].evaluate(context)
        result: Any = True
        for (op_str, negated), rhs_exp in zip(self._comparisons, self._operands[1:], strict=True):
            right = rhs_exp.evaluate(context)
            result = Operator.get_op(op_str).operate(left, right)
            if negated:
                result = not result
            if not result:
                return result
            left = right
        return result


class Unary_Minus_Expression(Expression):
    """Expression for arithmetic negation of an operand (e.g., ``-x``).

    Attributes:
        _operand (Expression): The expression to negate.
    """

    def __init__(self, parser_node: LRStackNode, operand: Expression) -> None:
        """Initialize the Unary_Minus_Expression.

        Args:
            parser_node (LRStackNode): The parser node from the parse tree.
            operand (Expression): The expression to arithmetically negate.
        """
        super().__init__(parser_node)
        self._operand: Expression = operand

    def evaluate(self, context: Knit_Script_Context) -> Any:
        """Evaluate the operand and return its arithmetic negation.

        Args:
            context (Knit_Script_Context): The current context of the knit_script_interpreter.

        Returns:
            Any: The negated value of the operand.
        """
        return -self._operand.evaluate(context)
