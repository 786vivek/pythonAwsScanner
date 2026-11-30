import subprocess
import os

env = os.environ.copy()
aws_access_key_id = ""
aws_secret_access_key = ""
env["AWS_ACCESS_KEY_ID"] = aws_access_key_id
env["AWS_SECRET_ACCESS_KEY"] = aws_secret_access_key
#env["AWS_DEFAULT_REGION"] = "us-east-1"

command = ["aws", "iam", "list-users"]

result = subprocess.run(command, capture_output=True, text=True, env=env)

print(result.stdout)
print(result.stderr)
# import subprocess
# import os

# class Rwacmdaws:
#     def __init__(self,rcmd):
#         env = os.environ.copy()
#     

       
#         self.run_aws_command(rcmd, env)

#     def run_aws_command(self,rcmd,env):

     
#         result = subprocess.run(rcmd, capture_output=True, text=True, env=env)

#         print(result.stdout)
#         print(result.stderr)
