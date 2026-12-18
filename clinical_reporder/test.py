
# ==================================================
# ADVANCED: ASSERT-BASED TESTS
# ==================================================

from .analysis import (
    age_band,
    waiting_band,
    calculate_rate
)


def run_tests():

    # TEST 1: Age band function
    assert age_band(10) == "0-12"

    # TEST 2: Waiting band function
    assert waiting_band(5) == "1-7 Days"

    # TEST 3: No-show rate calculation
    assert calculate_rate(100, 20) == 20.0

    print("\nAll 3 tests passed successfully!")


if __name__ == "__main__":

    run_tests()
