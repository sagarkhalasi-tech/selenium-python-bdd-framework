@regression
Feature: Shopping cart
  As a logged-in shopper
  I want to add and remove products
  So that I only buy what I need

  Background:
    Given I am logged in as "standard_user"

  @smoke
  Scenario: Adding a product updates the cart count
    When I add "Wireless Mouse" to the cart
    Then the cart badge should show 1

  Scenario Outline: Cart total is the sum of the prices
    When I add these products to the cart: <products>
    And I open the cart
    Then the cart should contain <number> items
    And the cart total should be <total>

    Examples: Combinations
      | products                      | number | total  |
      | Wireless Mouse                | 1      | 19.99  |
      | Laptop Backpack, Wireless Mouse | 2    | 69.98  |
      | Desk Lamp, Notebook Pack, USB-C Hub | 3 | 71.80 |

  Scenario: Removing a product from the cart
    Given I add these products to the cart: Desk Lamp, Notebook Pack
    And I open the cart
    When I remove "Desk Lamp" from the cart
    Then the cart should contain 1 items
    And the cart total should be 9.75

  Scenario: Empty cart message
    When I open the cart
    Then I should see that the cart is empty
