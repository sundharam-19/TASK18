Feature: Zen Portal Authentication

  Scenario: Successful Login and Logout
    Given I navigate to Zen Portal
    When I enter valid username "my_user" and password "my_pass"
    And I click the submit button
    Then I should be logged in successfully
    And I validate the logout button works

  Scenario: Unsuccessful Login
    Given I navigate to Zen Portal
    When I enter invalid credentials
    And I click the submit button
    Then I should see an error message

  Scenario: Validate Input Elements
    Given I navigate to Zen Portal
    Then I validate username and password input boxes are visible
    And I validate the submit button is functional
