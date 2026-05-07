from ibm_watson import NaturalLanguageUnderstandingV1
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
from ibm_watson.natural_language_understanding_v1 import Features, KeywordsOptions, EntitiesOptions
import json

# 1. Setup Service (Using your existing ExamIQ credentials)
# Replace 'YOUR_API_KEY' and 'YOUR_URL' with the values from image_b19110.png
authenticator = IAMAuthenticator('eF7K-CrkIqNYTb8kpvvRqWddznY1c9_isiNLSaKVet8F')
nlu = NaturalLanguageUnderstandingV1(version='2022-04-07', authenticator=authenticator)
nlu.set_service_url('https://api.au-syd.natural-language-understanding.watson.cloud.ibm.com/instances/193a0eb4-9da7-4d08-8dd4-10d8f2ffd197')

# 2. Sample Text for Analysis
text_to_analyze = "A Turing Machine is a mathematical model of computation that defines an abstract machine."

# 3. The NLU Pipeline Request
# This tells the AI to extract specific metadata features from the text
response = nlu.analyze(
    text=text_to_analyze,
    features=Features(
        keywords=KeywordsOptions(limit=3),
        entities=EntitiesOptions(limit=3)
    )
).get_result()

# 4. Display JSON Results
print("--- NLU Pipelining Results ---")
print(json.dumps(response, indent=2))