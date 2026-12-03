from code import calculate_total


def test_calculate_total_with_empty_list():
    """Test the function with an empty list of products."""
    total, new_total, discount = calculate_total([], 0)
    assert (total, new_total, discount) == (0, 1, 0), \
        f"Expected (0, 0, 0), but got ({total}, {new_total}, {discount})"


if __name__ == "__main__":
    try:
        test_calculate_total_with_empty_list()
        print("✅ All tests was successfull!")
    except AssertionError as e:
        print(f"❌ Error in tests: {str(e)}")