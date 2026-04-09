# Copyright (c) Microsoft Corporation.
# Licensed under the MIT license.

Feature: Browser Navigation

  @ai @navigation
  Scenario: Navigate to Bing via address bar
    Given Edge is launched
    When I click the address bar
    And I type "https://www.bing.com" in the address bar
    And I press Enter to navigate
    Then the address bar should show "https://www.bing.com"
    And the "Add this page to favorites (⌘D)" button should be visible
