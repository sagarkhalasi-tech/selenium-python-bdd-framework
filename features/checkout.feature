@regression
Feature: Checkout
  As a logged-in shopper
  I want to pay for the items in my cart
  So that I receive my order

  Background:
    Given I am logged in as "standard_user"

  @smoke @e2e
  Scenario: Complete a purchase
    Given I add these products to the cart: Mechanical Keyboard, Steel Water Bottle
    And I open the cart
    When I start the checkout
    And I place an order for "Asha" "Patel" "asha@example.com" "380001"
    Then I should see the order confirmation
    And the amount charged should be 104.00

  Scenario Outline: Checkout form shows validation errors
    Given I add these products to the cart: Notebook Pack
    And I open the cart
    When I start the checkout
    And I place an order for "<first>" "<last>" "<email>" "<zip>"
    Then the "<field>" field should show the error "<error>"

    Examples: Invalid details
      | first | last  | email            | zip    | field | error                         |
      |       | Patel | asha@example.com | 380001 | first | First name is required        |
      | Asha  |       | asha@example.com | 380001 | last  | Last name is required         |
      | Asha  | Patel | not-an-email     | 380001 | email | Enter a valid email address   |
      | Asha  | Patel | asha@example.com | 12     | zip   | Zip code must be 5 or 6 digits |
      | Asha  | Patel | asha@example.com | abcde  | zip   | Zip code must be 5 or 6 digits |

  Scenario: Checkout with an empty cart goes back to the cart
    When I open the checkout page directly
    Then I should see that the cart is empty
