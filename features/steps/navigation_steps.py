# Copyright (c) Microsoft Corporation.
# Licensed under the MIT license.
#
# Steps specific to the Browser Navigation feature.

from behave import then
from features.environment import call_tool_sync, get_tool_json


@then('the address bar should show "{expected_url}"')
def step_verify_address_bar(context, expected_url):
    result = call_tool_sync(
        context,
        context.session.call_tool(
            name="verify_element_attribute",
            arguments={
                "caller": "behave-mac",
                "locator_strategy": "AppiumBy.ACCESSIBILITY_ID",
                "locator_value": "Address and search bar",
                "attribute_name": "value",
                "expected_value": expected_url,
                "rule": "==",
                "step": "",
                "scenario": context.scenario.name
            }
        )
    )
    response = get_tool_json(result)
    assert response and response.get('status') == 'success', \
        f"Address bar does not show '{expected_url}': {response}"
