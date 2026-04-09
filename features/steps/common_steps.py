# Copyright (c) Microsoft Corporation.
# Licensed under the MIT license.
#
# Common steps shared across all feature modules.

import time
from behave import given, when, then
from features.environment import call_tool_sync, get_tool_json


@given('Edge is launched')
def step_launch_edge(context):
    result = call_tool_sync(
        context,
        context.session.call_tool(
            name="app_launch",
            arguments={"caller": "behave-mac"}
        )
    )
    response = get_tool_json(result)
    assert response and response.get('status') == 'success', \
        f"Failed to launch Edge: {response}"
    time.sleep(3)


@when('I click the address bar')
def step_click_address_bar(context):
    result = call_tool_sync(
        context,
        context.session.call_tool(
            name="click_element",
            arguments={
                "caller": "behave-mac",
                "locator_strategy": "AppiumBy.ACCESSIBILITY_ID",
                "locator_value": "Address and search bar",
                "step": "I click the address bar",
                "scenario": context.scenario.name
            }
        )
    )
    response = get_tool_json(result)
    assert response and response.get('status') == 'success', \
        f"Failed to click address bar: {response}"


@when('I type "{url}" in the address bar')
def step_type_url(context, url):
    result = call_tool_sync(
        context,
        context.session.call_tool(
            name="send_keys",
            arguments={
                "caller": "behave-mac",
                "locator_strategy": "AppiumBy.ACCESSIBILITY_ID",
                "locator_value": "Address and search bar",
                "text": url,
                "step": "",
                "scenario": context.scenario.name
            }
        )
    )
    response = get_tool_json(result)
    assert response and response.get('status') == 'success', \
        f"Failed to type URL '{url}': {response}"


@when('I press Enter to navigate')
def step_press_enter(context):
    result = call_tool_sync(
        context,
        context.session.call_tool(
            name="press_key",
            arguments={
                "caller": "behave-mac",
                "key": "return",
                "step": "",
                "scenario": context.scenario.name
            }
        )
    )
    response = get_tool_json(result)
    assert response and response.get('status') == 'success', \
        f"Failed to press Enter: {response}"
    time.sleep(3)


@when('I click the "{button_name}" button')
def step_click_button(context, button_name):
    result = call_tool_sync(
        context,
        context.session.call_tool(
            name="click_element",
            arguments={
                "caller": "behave-mac",
                "locator_strategy": "AppiumBy.ACCESSIBILITY_ID",
                "locator_value": button_name,
                "step": "",
                "scenario": context.scenario.name
            }
        )
    )
    response = get_tool_json(result)
    assert response and response.get('status') == 'success', \
        f"Failed to click button '{button_name}': {response}"


@when('I press "{shortcut}" keyboard shortcut')
def step_press_shortcut(context, shortcut):
    result = call_tool_sync(
        context,
        context.session.call_tool(
            name="press_key",
            arguments={
                "caller": "behave-mac",
                "key": shortcut,
                "step": "",
                "scenario": context.scenario.name
            }
        )
    )
    response = get_tool_json(result)
    assert response and response.get('status') == 'success', \
        f"Failed to press shortcut '{shortcut}': {response}"
    time.sleep(2)


@then('the "{element_name}" button should be visible')
def step_verify_button_visible(context, element_name):
    result = call_tool_sync(
        context,
        context.session.call_tool(
            name="verify_element_exists",
            arguments={
                "caller": "behave-mac",
                "locator_strategy": "AppiumBy.ACCESSIBILITY_ID",
                "locator_value": element_name,
                "step": "",
                "scenario": context.scenario.name
            }
        )
    )
    response = get_tool_json(result)
    assert response and response.get('status') == 'success', \
        f"Element '{element_name}' not visible: {response}"
