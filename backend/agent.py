from google.adk.agents import LoopAgent, LlmAgent, SequentialAgent
from google.adk.agents.callback_context import CallbackContext
import dotenv
dotenv.load_dotenv()

model = "gemini-2.5-flash"

buggy_code = """
def calculate_average(numbers):
    return sum(numbers) / len(numbers)

# Bug: fails with empty list
avg = calculate_average([])
print(avg)
"""

def update_initial_topic_state(callback_context: CallbackContext):
    if 'code' not in callback_context.state:
        callback_context.state['code'] = buggy_code

code_analyzer = LlmAgent(
    name="Analyzer",
    model=model,
    instruction="""
    Analyze the following Python code and identify:
    - Bugs
    - Edge cases
    - Potential runtime errors

    Code:
    {code}
    """,
    output_key="analysis",
    include_contents='none'
)

fix_and_test = LlmAgent(
    name="FixAndTest",
    model=model,
    instruction="""
    You are a Python expert.

    Input Code:
    {code}

    Bug Analysis:
    {analysis}

    Tasks:
    1. Fix the code
    2. Handle edge cases properly
    3. Create test cases
    4. Mentally execute tests

    Output STRICTLY in this format:

    FIXED_CODE:
    <fixed code>

    TESTS:
    <test cases>

    RESULT:
    SUCCESS or FAIL
    """,
    output_key="final_output",
    include_contents='none'
)

bug_loop = LoopAgent(
    name="BugLoop",
    sub_agents=[fix_and_test],
    max_iterations=1   
)

smart_fixer = SequentialAgent(
    name="SmartFixer",
    sub_agents=[code_analyzer, bug_loop],
    before_agent_callback=update_initial_topic_state
)

root_agent = smart_fixer