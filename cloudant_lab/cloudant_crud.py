from ibm_cloudant_databases_v1 import CloudantV1
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
import json

# 1. Setup Service using your credentials
authenticator = IAMAuthenticator('RZkv7NyN5ftu5pkfKReVg3N1Y99E1o76ibv6OabZwbi-')
service = CloudantV1(authenticator=authenticator)
service.set_service_url('https://e10b8929-c2c0-40e-9d51-f9e0365b8592-bluemix.cloudant.com')

# Use examiq_results or a new test database
db_name = 'examiq_results' 

# 2. CREATE: Add a new quiz result or question
question_doc = {
    "subject": "TOC",
    "question": "Define a Finite Automaton.",
    "difficulty": "Medium"
}

print("Creating document...")
create_response = service.post_document(db=db_name, document=question_doc).get_result()
doc_id = create_response['id']
print(f"Document Created with ID: {doc_id}")

# 3. READ: Fetch the question back
read_response = service.get_document(db=db_name, doc_id=doc_id).get_result()
print(f"Retrieved Question: {read_response['question']}")

# 4. UPDATE: Change metadata
read_response['difficulty'] = 'Hard'
service.post_document(db=db_name, document=read_response).get_result()
print("Document Updated successfully.")

# 5. DELETE: Remove the document
# service.delete_document(db=db_name, doc_id=doc_id, rev=read_response['_rev']).get_result()
# print("Document Deleted.")