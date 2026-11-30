import boto3

import subprocess
import os

class Awspythonmethods:
    def __init__(self, iam_client):
        self.iam = iam_client
   
 
    # Method to print list of users
    def print_users(self):
        response = self.iam.list_users()

        print("AWS IAM Users:")

        for user in response['Users']:
            print(user['UserName'])

    # Method to print list of groups
    def print_groups(self):
        response = self.iam.list_groups()

        print("\nAWS IAM Groups:")
        for group in response['Groups']:
            print(group['GroupName'])

    def create_user(self, user_name):
        try:
            response = self.iam.create_user(UserName=user_name)
            print(f"User '{user_name}' created successfully.")
        except Exception as e:
            print(f"Error creating user: {e}")      

    def delete_user(self, user_name):
        try:
            response = self.iam.delete_user(UserName=user_name)
            print(f"User '{user_name}' deleted successfully.")
        except Exception as e:
            print(f"Error deleting user: {e}")      

    def assign_user_to_group(self, user_name, group_name):
        try:
            response = self.iam.add_user_to_group(GroupName=group_name, UserName=user_name)
            print(f"User '{user_name}' added to group '{group_name}' successfully.")
        except Exception as e:
            print(f"Error adding user to group: {e}")              
            
    def list_of_policies(self):
        try:
            response = self.iam.list_policies(Scope='AWS')
            print("AWS IAM Policies:")
            for policy in response['Policies']:
                print(policy['PolicyName'])
        except Exception as e:
            print(f"Error listing policies: {e}")

    def rwa_cmd_aws(self,rcmd):
        env = os.environ.copy()
        aws_access_key_id = ""
        aws_secret_access_key = ""
        env["AWS_ACCESS_KEY_ID"] = aws_access_key_id
        env["AWS_SECRET_ACCESS_KEY"] = aws_secret_access_key
        #env["AWS_DEFAULT_REGION"] = "us-east-1"
        #command = ["aws", "iam", "list-users"]
        print(f"\nRunning AWS CLI Command: {rcmd}")
        command = rcmd

        result = subprocess.run(command, shell=True, capture_output=True, text=True, env=env)

        print(result.stdout)
        #print(result.stderr)
