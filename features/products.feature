@regression
Feature: Product search and list
  As a logged-in shopper
  I want to search and filter products
  So that I can find what I want quickly

  Background:
    Given I am logged in as "standard_user"

  @smoke
  Scenario: All products are listed after login
    Then I should see 8 products

  Scenario Outline: Search products by name
    When I search for "<query>"
    Then I should see <count> products
    And the first product should be "<first_product>"

    Examples: Names with results
      | query    | count | first_product       |
      | mouse    | 1     | Wireless Mouse      |
      | KEYBOARD | 1     | Mechanical Keyboard |
      | bag      | 1     | Travel Duffel Bag   |
      | o        | 5     | Laptop Backpack     |

  Scenario Outline: Filter products by category
    When I filter products by category "<category>"
    Then I should see <count> products

    Examples: Categories
      | category    | count |
      | bags        | 2     |
      | electronics | 3     |
      | home        | 2     |
      | stationery  | 1     |

  Scenario: Search with no match shows a message
    When I search for "unicorn"
    Then I should see 0 products
    And I should see the message "No products match your search"

  Scenario: Price is shown with two decimals
    Then the price of "Wireless Mouse" should be 19.99
