import pytest

from foxtale_automation.pages.auth_page import AuthPage


@pytest.mark.auth
@pytest.mark.hourly
def test_guest_user_hits_auth_surface(page):
    auth_page = AuthPage(page)
    auth_page.open_login_entrypoint()
    auth_page.assert_guest_is_prompted_for_auth()


@pytest.mark.auth
@pytest.mark.hourly
def test_saved_session_can_open_account(authenticated_page):
    auth_page = AuthPage(authenticated_page)
    auth_page.open_login_entrypoint()
    auth_page.assert_authenticated_surface()

