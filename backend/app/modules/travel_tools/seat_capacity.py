"""Estimate remaining seats from manually entered counts, not live occupancy."""
from .calculator_inputs import number, whole

def capacity_remaining(values):
    capacity = whole(values, "capacity", 1000000)
    occupied = whole(values, "occupied", 1000000)
    if occupied > capacity:
        raise ValueError("occupied")
    return capacity - occupied

def calculate(values):
    result = capacity_remaining(values)
    return f"{result} seats remaining"
