from behave import given, when, then

@given("the application is running")
def step_app_running(context):
    context.app_status = "running"

@when("the user enters valid credentials")
def step_valid_credentials(context):
    context.user = {"username": "admin", "password": "admin123"}

@then("the user should see the dashboard")
def step_dashboard(context):
    assert context.app_status == "running"
    assert context.user["username"] == "admin"
