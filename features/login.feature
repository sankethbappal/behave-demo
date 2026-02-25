Feature: Login functionality

  Scenario: Successful login
    Given the application is running
    When the user enters valid credentials
    Then the user should see the dashboard
