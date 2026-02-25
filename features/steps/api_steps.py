from behave import given, when, then
from utils.api_client import APIClient

@given("the API endpoint is available")
def step_api_available(context):
    context.base_url = context.config_data.BASE_URL

@when("I send a GET request")
def step_send_get(context):
    client = APIClient(context.base_url)
    context.response = client.get()

@then("the response status code should be 200")
def step_validate_status(context):
    assert context.response.status_code == 200
