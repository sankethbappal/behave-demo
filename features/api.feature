Feature: API Testing

  Scenario: Validate GET API response
    Given the API endpoint is available
    When I send a GET request
    Then the response status code should be 200
