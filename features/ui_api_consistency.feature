@regression
Feature: UI and API agree
  The website page and the JSON API must show the same data.

  Scenario Outline: Price on the page matches the API price
    Given I am logged in as "standard_user"
    Then the price of "<name>" on the page matches the API price

    Examples: Products
      | name                |
      | Laptop Backpack     |
      | Mechanical Keyboard |
      | Notebook Pack       |
