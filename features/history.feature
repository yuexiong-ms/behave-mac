# Copyright (c) Microsoft Corporation.
# Licensed under the MIT license.

Feature: History

  @ai @history
  Scenario: Open History panel via keyboard shortcut
    Given Edge is launched
    When I click the address bar
    And I type "https://www.bing.com" in the address bar
    And I press Enter to navigate
    And I press "command+y" keyboard shortcut
    Then the "Search history" button should be visible
    And the "Delete Browsing Data" button should be visible
