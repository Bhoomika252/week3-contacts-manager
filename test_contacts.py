# test_contacts.py

id="7v4qka"
from contacts_manager import validate_phone, validate_email


def test_validate_phone():

    print("Testing Phone Validation")

    # Valid numbers
    assert validate_phone("9876543210")[0] == True
    assert validate_phone("+1 234 567 8900")[0] == True

    # Invalid numbers
    assert validate_phone("123")[0] == False
    assert validate_phone("abcd1234")[0] == False

    print("✅ Phone validation tests passed!")


def test_validate_email():

    print("Testing Email Validation")

    # Valid emails
    assert validate_email("john@example.com") == True
    assert validate_email("test123@gmail.com") == True

    # Invalid emails
    assert validate_email("john@gmail") == False
    assert validate_email("abc.com") == False

    print("✅ Email validation tests passed!")


def run_tests():

    print("\n==============================")
    print("RUNNING TEST CASES")
    print("==============================\n")

    test_validate_phone()
    test_validate_email()

    print("\n🎉 All tests completed successfully!")


if __name__ == "__main__":
    run_tests()

