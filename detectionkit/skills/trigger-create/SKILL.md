---
name: trigger-create
description: Creates Python TTP triggers for AWS CloudTrail environments for Purple Team purposes. The trigger will be stored in the "triggers_cli/triggers" directory and should be invoked with the Python "triggers_cli" module. Use when the user identified a TTP and wants to create a trigger that simulates the behaviour and cleans up everything afterwards.
---

## Instructions

1. The user will ask for the creation of a trigger that generates a single or multiple trace of AWS API Calls into an AWS account.
2. You will create a Python file inside "triggers_cli/triggers/" (following the structure of the existing triggers) that should be triggered with the command "python -m triggers_cli trigger #{created_trigger}.py"
3. Make sure the trigger includes functionality that trigger the event but also cleans up the changes made.