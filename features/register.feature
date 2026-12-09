@regression @validation
Feature: Registration form validation
  As a new visitor
  I want clear messages when my form is wrong
  So that I can fix it and register

  Background:
    Given I am on the registration page

  @smoke
  Scenario: Register with valid details
    When I register with these details:
      | username | email            | password   | confirm    | age |
      | asha_qa  | asha@example.com | Passw0rd99 | Passw0rd99 | 32  |
    And I accept the terms
    And I submit the registration form
    Then I should see the welcome message "Welcome, asha_qa!"

  Scenario Outline: Each invalid field shows its own error
    When I register with these details:
      | username   | email   | password   | confirm   | age   |
      | <username> | <email> | <password> | <confirm> | <age> |
    And I accept the terms
    And I submit the registration form
    Then the "<field>" field should show the registration error "<error>"

    Examples: Wrong values
      | username | email            | password   | confirm    | age | field    | error                                  |
      | abc      | asha@example.com | Passw0rd99 | Passw0rd99 | 32  | username | Username must be at least 4 characters |
      | asha_qa  | asha.example.com | Passw0rd99 | Passw0rd99 | 32  | email    | Enter a valid email address            |
      | asha_qa  | asha@example.com | short1     | short1     | 32  | password | Password needs 8+ characters and a number |
      | asha_qa  | asha@example.com | NoNumbers  | NoNumbers  | 32  | password | Password needs 8+ characters and a number |
      | asha_qa  | asha@example.com | Passw0rd99 | Different1 | 32  | confirm  | Passwords do not match                 |
      | asha_qa  | asha@example.com | Passw0rd99 | Passw0rd99 | 17  | age      | Age must be between 18 and 100         |
      | asha_qa  | asha@example.com | Passw0rd99 | Passw0rd99 | abc | age      | Age must be between 18 and 100         |

  Scenario: Terms must be accepted
    When I register with these details:
      | username | email            | password   | confirm    | age |
      | asha_qa  | asha@example.com | Passw0rd99 | Passw0rd99 | 32  |
    And I submit the registration form
    Then the "terms" field should show the registration error "You must accept the terms"

  Scenario: An empty form shows all errors at once
    When I submit the registration form
    Then I should see 5 registration errors
