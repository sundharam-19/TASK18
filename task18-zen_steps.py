from behave import given, when, then
from pages.zen_page import ZenPage

@given('I navigate to Zen Portal')
def step_impl(context):
    context.driver.get("https://your-zen-portal-url.com")
    context.zen_page = ZenPage(context.driver)

@when('I enter valid username "{user}" and password "{pwd}"')
def step_impl(context, user, pwd):
    context.zen_page.enter_credentials(user, pwd)

@then('I validate username and password input boxes are visible')
def step_impl(context):
    assert context.zen_page.is_input_box_displayed()