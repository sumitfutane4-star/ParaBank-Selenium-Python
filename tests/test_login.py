from pages.login_page import LoginPage
import utilities.config as config
import time

# -------------------------------------------------------
# Test 1: Valid Login
# -------------------------------------------------------
def test_valid_login(setup):
    driver = setup
    login = LoginPage(driver)

    login.login(config.VALID_USERNAME, config.VALID_PASSWORD)
    time.sleep(2)

    assert login.is_logged_in() is True
    print("✔ Valid login test passed")


# -------------------------------------------------------
# Test 2: Invalid Login
# -------------------------------------------------------
def test_invalid_login(setup):
    driver = setup
    login = LoginPage(driver)

    login.login(config.INVALID_USERNAME, config.INVALID_PASSWORD)
    time.sleep(2)

    msg = login.get_error_message()

    assert msg is not None
    assert "The username and password could not be verified." in msg
    print("✔ Invalid login test passed")


# -------------------------------------------------------
# Test 3: Session Timeout Simulation
# -------------------------------------------------------
def test_session_timeout(setup):
    driver = setup
    login = LoginPage(driver)

    login.login(config.VALID_USERNAME, config.VALID_PASSWORD)
    time.sleep(2)

    assert login.is_logged_in() is True

    # Simulate inactivity (Parabank resets session ~60 sec)
    time.sleep(70)

    driver.refresh()
    time.sleep(2)

    # Logout must disappear after timeout
    assert login.is_logged_in() is False

    print("✔ Session timeout test passed")


# -------------------------------------------------------
# Test 4: Logout Button Verification
# -------------------------------------------------------
def test_logout_button(setup):
    driver = setup
    login = LoginPage(driver)

    login.login(config.VALID_USERNAME, config.VALID_PASSWORD)
    time.sleep(2)

    assert login.is_logged_in() is True

    login.click(login.logout_link)
    time.sleep(2)

    assert login.is_logged_in() is False

    print("✔ Logout button verification test passed")
