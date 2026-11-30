import boto3
#from Rwacmdaws import Rwacmdaws
from Awspythonmethods import Awspythonmethods


# Replace with your credentials
aws_access_key_id = ""
aws_secret_access_key = ""

# Create IAM client with credentials
iam = boto3.client(
    'iam',
    aws_access_key_id=aws_access_key_id,
    aws_secret_access_key=aws_secret_access_key
)
# Run the class
print("Running AWS IAM Manager...")

obj = Awspythonmethods(iam)
obj.print_users()
obj.print_groups()
obj.create_user("pythonsecuser")
obj.delete_user("pythonsecuser")
obj.assign_user_to_group("pythoncreateuser", "testgroup")
obj.list_of_policies()
print("\nRunning AWS CLI Raw Command...")
rcmd="aws iam list-users"
obj.rwa_cmd_aws(rcmd)

