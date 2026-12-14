---
name: trigger-detect
description: Create a Terraform "aws_cloudwatch_event_rule" resource in the main.tf of "terraform\modules\aws-eventbridge" module. The resource creates an AWS EventBridge Rule that detects the trigger launched and associates the AWS Lambda telegram alerter as a target. It also takes care of the policies and roles in data.tf necessary to launch the Lambda function like the "purplelab-create-iam-user-rule" example. Use when the associated Python trigger is already existing inside "triggers_cli/triggers" and the user wants to verify that the TTP is taking place and the EventBridge rule detects it and sends the alert to Telegram.
---

## Instructions
1. Identify the Python trigger that has been created, understand the API Call, and the event that will be triggered in the AWS CloudTrail service.
2. Use this knowledge to create a Terraform "aws_cloudwatch_event_rule" resource similar to the already existing one in the file "terraform\modules\aws-eventbridge\main.tf".
3. Attach the same policies and roles needed by the resource to be as similar as possible to the already existing rule.
4. Make sure the EventBridge rule triggers the already existing AWS Lambda resource "telegram_alerter" inside "terraform\modules\aws-eventbridge\lambda.tf", again, all policies and IAM resources must be met.
5. If everything is fine at this point, then the changes can be deployed to the AWS Account via Terraform with the AWS Credentials in the "~/.aws/credentials" file.