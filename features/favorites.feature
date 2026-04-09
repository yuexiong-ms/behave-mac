# Copyright (c) Microsoft Corporation.
# Licensed under the MIT license.

Feature: Favorites

  @ai @favorites
  Scenario: Open Favorites panel from toolbar
    Given Edge is launched
    When I click the address bar
    And I type "https://www.bing.com" in the address bar
    And I press Enter to navigate
    And I click the "Favorites" button
    Then the "Add This Page to Favorites…" button should be visible
    And the "Search favorites" button should be visible
