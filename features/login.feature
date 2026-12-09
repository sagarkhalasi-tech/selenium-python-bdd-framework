@regression
Feature: Login
  As a shopper
  I want to log in to the demo shop
  So that I can see products and buy them

  Background:
    Given I am on the login page

  @smoke
  Scenario: Successful login with a valid user
    When I log in as "standard_user" with password "secret123"
    Then I should be on the products page

  @smoke
  Scenario: Logout returns to the login page
    Given I log in as "standard_user" with password "secret123"
    When I log out
    Then I should see the login form

  Scenario Outline: Login fails with wrong details
    When I log in as "<username>" with password "<password>"
    Then I should see the login error "<message>"

    Examples: Invalid details
      | username      | password  | message                      |
      | standard_user | wrong     | Invalid username or password |
      | unknown_user  | secret123 | Invalid username or password |
      | locked_user   | secret123 | This user has been locked out |
      |               | secret123 | Username is required         |
      | standard_user |           | Password is required         |

  Scenario: Products page needs a login
    When I open the products page directly
    Then I should see the login form
