@api @regression
Feature: Demo shop JSON API
  The website also offers a small JSON API.
  These scenarios use the requests library and need no browser.

  @smoke
  Scenario: Health check
    When I call the health endpoint
    Then the response status should be 200
    And the JSON field "status" should be "ok"

  Scenario: List all products
    When I list products
    Then the response status should be 200
    And the product count should be 8

  Scenario Outline: Search products through the API
    When I list products with search "<query>"
    Then the product count should be <count>

    Examples: Searches
      | query | count |
      | mouse | 1     |
      | a     | 6     |
      | zzz   | 0     |

  Scenario Outline: Get one product by id
    When I get product <id>
    Then the response status should be <status>

    Examples: Ids
      | id  | status |
      | 1   | 200    |
      | 8   | 200    |
      | 999 | 404    |

  Scenario Outline: API login
    When I log in through the API as "<username>" with password "<password>"
    Then the response status should be <status>

    Examples: Credentials
      | username      | password  | status |
      | standard_user | secret123 | 200    |
      | standard_user | wrong     | 401    |
      | locked_user   | secret123 | 403    |

  Scenario: Create an order with a valid token
    Given I am logged in through the API as "standard_user"
    When I create an order with items 3, 6
    Then the response status should be 201
    And the order total should be 34.99

  Scenario: Create an order without a token is rejected
    When I create an order with items 1
    Then the response status should be 401

  Scenario Outline: Invalid order requests are rejected
    Given I am logged in through the API as "standard_user"
    When I create an order with items <items>
    Then the response status should be 400

    Examples: Bad items
      | items |
      | 999   |
      | 1, 999 |
