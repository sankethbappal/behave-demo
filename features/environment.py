from config.configuration import TestConfig

def before_all(context):
    print("==== Test Execution Started ====")
    context.config_data = TestConfig()

def before_scenario(context, scenario):
    print(f"Starting Scenario: {scenario.name}")

def after_scenario(context, scenario):
    print(f"Finished Scenario: {scenario.name}")

def after_all(context):
    print("==== Test Execution Completed ====")
