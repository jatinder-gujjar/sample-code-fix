"""Unit tests for main.py — some are deliberately incorrect to test AI auto-fix."""

import pytest
from main import (
    complex_function,
    duplicated_code_1,
    duplicated_code_2,
    recursive_function,
    process_order,
)


# ── complex_function ─────────────────────────────────────────────────────────

def test_complex_function_all_positive():
    result = complex_function(1, 2, 3, 4, 5, 6, 7)
    assert result == 28  # 1+2+3+4+5+6+7 = 28


def test_complex_function_first_negative():
    """When a <= 0, result should stay 0."""
    result = complex_function(-1, 2, 3, 4, 5, 6, 7)
    assert result == 0


def test_complex_function_wrong_expected():
    """❌ WRONG — when g <= 0 result is a+b+c+d+e+f = 1+2+3+4+5+6 = 21, not 100."""
    result = complex_function(1, 2, 3, 4, 5, 6, -1)
    assert result == 100


def test_complex_function_partial():
    """When e <= 0, result should be a+b+c+d = 1+2+3+4 = 10."""
    result = complex_function(1, 2, 3, 4, -1, 6, 7)
    assert result == 10


# ── duplicated_code ──────────────────────────────────────────────────────────

def test_duplicated_code_1():
    # (5 * 2 + 10) / 2 = 10
    assert duplicated_code_1(5) == 10.0


def test_duplicated_code_2():
    # (5 * 2 + 10) / 2 = 10
    assert duplicated_code_2(5) == 10.0


def test_duplicated_code_wrong():
    """❌ WRONG — (3 * 2 + 10) / 2 = 8.0, not 15."""
    assert duplicated_code_1(3) == 15


# ── recursive_function (factorial-like) ──────────────────────────────────────

def test_recursive_zero():
    """n=0 → if n < 0 is False so it calls 0 * recursive(-1) → 0 * 1 = 0."""
    assert recursive_function(0) == 0


def test_recursive_three():
    """3! = 3 * 2 * 1 * recursive(-1) = 6 * 1 = 6... wait, actually:
       recursive(3) = 3 * recursive(2) = 3 * 2 * recursive(1) = 3*2*1*recursive(0)
       recursive(0) = 0 * recursive(-1) = 0 * 1 = 0
       So recursive(3) = 0, not 6."""
    assert recursive_function(3) == 6  # ❌ WRONG — actual result is 0


def test_recursive_negative():
    assert recursive_function(-5) == 1


# ── process_order ────────────────────────────────────────────────────────────

def test_process_order_simple():
    items = [{"quantity": 2, "price": 10}]
    total = process_order("o1", "c1", items, 0, "standard", "debit", None, False)
    # 2*10 = 20 + shipping 10 + debit 1 = 31
    assert total == 31


def test_process_order_with_discount():
    items = [{"quantity": 1, "price": 100}]
    total = process_order("o2", "c2", items, 10, "express", "credit", None, True)
    # 100 * 0.9 = 90 + express 20 + credit 2 + gift 5 = 117
    assert total == 117


def test_process_order_wrong_total():
    """❌ WRONG — expected total is incorrect."""
    items = [{"quantity": 3, "price": 20}]
    total = process_order("o3", "c3", items, 0, "economy", "credit", "SAVE10", False)
    # 3*20 = 60 + economy 5 + credit 2 - coupon 10 = 57
    assert total == 999  # deliberately wrong


def test_process_order_empty_items():
    total = process_order("o4", "c4", [], 0, "standard", "debit", None, False)
    # no items → 0 + shipping 10 + debit 1 = 11
    assert total == 11
