import logging
import boto3

LOGGER = logging.getLogger()

USER_NAME = 'purplelab-admin-user'
ADMIN_POLICY_ARN = 'arn:aws:iam::aws:policy/AdministratorAccess'


def main():
    """Create a new IAM User, attach the AdministratorAccess policy to it,
    then detach the policy and delete the user to clean up."""
    LOGGER.info("Triggering admin policy attachment to a newly created user.")

    iam = boto3.client('iam')

    creation = iam.create_user(
        UserName=USER_NAME,
        Tags=[
            {
                'Key': 'scenario',
                'Value': 'purplelab'
            }
        ],
    )

    LOGGER.info(f"""
    [+] User successfully created:
    Arn: {creation['User']['Arn']}
    UserId: {creation['User']['UserId']}
    UserName: {creation['User']['UserName']}
    """)

    iam.attach_user_policy(
        UserName=USER_NAME,
        PolicyArn=ADMIN_POLICY_ARN,
    )

    LOGGER.info(f"""
    [+] AdministratorAccess policy successfully attached:
    UserName: {USER_NAME}
    PolicyArn: {ADMIN_POLICY_ARN}
    """)

    iam.detach_user_policy(
        UserName=USER_NAME,
        PolicyArn=ADMIN_POLICY_ARN,
    )

    LOGGER.info(f"""
    [+] AdministratorAccess policy successfully detached:
    UserName: {USER_NAME}
    PolicyArn: {ADMIN_POLICY_ARN}
    """)

    iam.delete_user(
        UserName=USER_NAME
    )

    LOGGER.info(f"""
    [+] User successfully deleted:
    Arn: {creation['User']['Arn']}
    UserId: {creation['User']['UserId']}
    UserName: {creation['User']['UserName']}
    """)


if __name__ == "__main__":
    main()
