"""
Calculator logic module - Version 1.0

Contains all non-GUI logic for validating inputs and performing calculations.
"""

from dataclasses import dataclass
from typing import Optional


# Named constants for error messages
ERROR_BOTH_NUMBERS_REQUIRED = "Please enter both numbers."
ERROR_INVALID_NUMBERS = "Please enter valid numbers."
ERROR_DIVIDE_BY_ZERO = "Cannot divide by zero."


@dataclass
class CalculationResult:
    """
    Represents the outcome of a calculation attempt.

    Attributes:
        success: True if calculation succeeded, False otherwise.
        value: The numeric result if success is True, otherwise None.
        error_message: A human-readable error message if success is False.
    """
    success: bool
    value: Optional[float] = None
    error_message: Optional[str] = None


def parse_number(value: str) -> Optional[float]:
    """
    Attempt to parse a string into a float.

    Returns:
        float if parsing succeeds, otherwise None.
    """
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def validate_inputs(first_input: str, second_input: str) -> Optional[str]:
    """
    Validate that both inputs are present and numeric.

    Args:
        first_input: Text from the first input field.
        second_input: Text from the second input field.

    Returns:
        None if inputs are valid, otherwise an error message string.
    """
    if not first_input.strip() or not second_input.strip():
        return ERROR_BOTH_NUMBERS_REQUIRED

    first_number = parse_number(first_input)
    second_number = parse_number(second_input)

    if first_number is None or second_number is None:
        return ERROR_INVALID_NUMBERS

    return None


def perform_calculation(first_input: str, second_input: str, operation: str) -> CalculationResult:
    """
    Perform the requested calculation using the provided inputs.

    Args:
        first_input: Text from the first input field.
        second_input: Text from the second input field.
        operation: Operation name: 'add', 'subtract', 'multiply', or 'divide'.

    Returns:
        CalculationResult describing success, result value, or error.
    """
    # Validate basic input requirements
    validation_error = validate_inputs(first_input, second_input)
    if validation_error is not None:
        return CalculationResult(success=False, error_message=validation_error)

    # At this point, both inputs are non-empty and numeric
    first_number = float(first_input)
    second_number = float(second_input)

    # Handle division by zero
    if operation == "divide" and second_number == 0:
        return CalculationResult(success=False, error_message=ERROR_DIVIDE_BY_ZERO)

    # Perform the selected operation
    if operation == "add":
        result_value = first_number + second_number
    elif operation == "subtract":
        result_value = first_number - second_number
    elif operation == "multiply":
        result_value = first_number * second_number
    elif operation == "divide":
        result_value = first_number / second_number
    else:
        # Unknown operation - should not happen if GUI is wired correctly
        return CalculationResult(success=False, error_message="Unknown operation.")

    return CalculationResult(success=True, value=result_value)