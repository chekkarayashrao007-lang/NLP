from ibm_watson import TextToSpeechV1
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator

# 1. Paste your API Key from image_d82cc1.png here
authenticator = IAMAuthenticator('kS4vEcT5mAqOlqMxv3MBgLg6XA-mpRHVlIvLv50xblvt')
tts = TextToSpeechV1(authenticator=authenticator)

# 2. Paste your Service URL from image_d82cc1.png here
tts.set_service_url('https://api.au-syd.text-to-speech.watson.cloud.ibm.com/instances/624af261-133e-4a9e-9dee-1e4199f88fdf')

# 3. Create the audio file
with open('output.mp3', 'wb') as audio_file:
    res = tts.synthesize(
        'Practical 6 is successful. Text to speech conversion complete.',
        accept='audio/mp3',
        voice='en-US_AllisonV3Voice'
    ).get_result()
    audio_file.write(res.content)

print("Audio file 'output.mp3' has been generated!")