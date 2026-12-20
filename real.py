import os
from qiskit_ibm_runtime import QiskitRuntimeService

# * api key environ var
api_key = os.environ["IBM_API_KEY"]


service = QiskitRuntimeService.save_account(
    token= api_key, # IBM Cloud API key.
    # Your token is confidential. Do not share your token in public code.
    instance="crn" # Optionally specify the instance to use.
    #plans_preference="['open', 'premium']", # Optionally set the types of plans to prioritize.  This is ignored if the instance is specified.
    # Additionally, instances of a certain plan type are excluded if the plan name is not specified.
    #region="us-east", # Optionally set the region to prioritize. Accepted values are 'us-east' or 'eu-de'. This is ignored if the instance is specified.
    #name="<account-name>", # Optionally name this set of account credentials. 
    #set_as_default=True, # Optionally set these as your default credentials.
)