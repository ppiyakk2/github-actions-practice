#!/usr/bin/env python3
"""
main.py 모듈의 테스트 파일
"""

import pytest
from main import add_numbers, multiply_numbers, calculate_average, is_prime


def test_add_numbers():
    """add_numbers 함수 테스트"""
    assert add_numbers(1, 2) == 3
    assert add_numbers(-1, 1) == 0
    assert add_numbers(0, 0) == 0
    assert add_numbers(3.5, 2.5) == 6.0


def test_multiply_numbers():
    """multiply_numbers 함수 테스트"""
    assert multiply_numbers(2, 3) == 6
    assert multiply_numbers(-2, 3) == -6
    assert multiply_numbers(0, 5) == 0
    assert multiply_numbers(2.5, 2) == 5.0


def test_calculate_average():
    """calculate_average 함수 테스트"""
    assert calculate_average([1, 2, 3, 4, 5]) == 3.0
    assert calculate_average([0, 0, 0]) == 0.0
    assert calculate_average([1.5, 2.5, 3.5]) == 2.5
    assert calculate_average([]) == 0.0


def test_is_prime():
    """is_prime 함수 테스트"""
    assert is_prime(2) == True
    assert is_prime(3) == True
    assert is_prime(4) == False
    assert is_prime(5) == True
    assert is_prime(6) == False
    assert is_prime(7) == True
    assert is_prime(1) == False
    assert is_prime(0) == False
    assert is_prime(-1) == False


if __name__ == "__main__":
    pytest.main([__file__])
