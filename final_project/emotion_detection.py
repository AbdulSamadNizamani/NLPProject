# import requests
# import json 

# def emotion_detector(text_to_analyze):
# URL = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
# Header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
# myobj = { "raw_document": { "text": text_to_analyze } } 

# response = requests.post(URL, json=myobj, headers=Header)
# formatted_response = json.loads(response.text)

# emotions = formatted_response['emotionPredictions'][0]['emotion']

# anger_score = emotions['anger']
# disgust_score = emotions['disgust']
# fear_score = emotions['fear']
# joy_score = emotions['joy']
# sadness_score = emotions['sadness']

# dominant_emotion = max(emotions, key=emotions.get)

# result = {
# 'anger': anger_score,
# 'disgust': disgust_score,
# 'fear': fear_score,
# 'joy': joy_score,
# 'sadness': sadness_score,
# 'dominant_emotion': dominant_emotion
# }

# return result


import requests
import json 

def emotion_detector(text_to_analyze):
URL = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
Header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
myobj = { "raw_document": { "text": text_to_analyze } } 

response = requests.post(URL, json=myobj, headers=Header)
### Task 7: Handle status code 400 for blank entries

if response.status_code == 400:
return {
'anger': None,
'disgust': None,
'fear': None,
'joy': None,
'sadness': None,
'dominant_emotion': None
} 

formatted_response = json.loads(response.text)
emotions = formatted_response['emotionPredictions']['emotion'] 

anger_score = emotions['anger']
disgust_score = emotions['disgust']
fear_score = emotions['fear']
joy_score = emotions['joy']
sadness_score = emotions['sadness'] 

dominant_emotion = max(emotions, key=emotions.get) 

result = {
'anger': anger_score,
'disgust': disgust_score,
'fear': fear_score,
'joy': joy_score,
'sadness': sadness_score,
'dominant_emotion': dominant_emotion
} 

return result



# Use of NRCLex Library for emotion_detection

# from nrclex import NRCLex

# def emotion_detector(text_to_analyze):
#     # 1. Check for empty or invalid text inputs
#     if not text_to_analyze or str(text_to_analyze).strip() == "":
#         return {
#             'anger': 0.0, 'disgust': 0.0, 'fear': 0.0, 
#             'joy': 0.0, 'sadness': 0.0, 'dominant_emotion': 'None'
#         }
        
#     # 2. Initialize the NRCLex object with your text
#     text_object = NRCLex(text_to_analyze)
    
#     # 3. Extract the raw scores (proportions normalized between 0.0 and 1.0)
#     # Note: NRCLex scores include 8 basic emotions and 2 sentiments
#     emotions = text_object.raw_emotion_scores
    
#     # 4. Extract individual scores securely (using .get() to default to 0.0 if word isn't found)
#     anger_score = emotions.get('anger', 0.0)
#     disgust_score = emotions.get('disgust', 0.0)
#     fear_score = emotions.get('fear', 0.0)
#     joy_score = emotions.get('joy', 0.0)
#     sadness_score = emotions.get('sadness', 0.0)
    
#     # 5. Determine the dominant emotion out of the targeted 5 emotions
#     target_emotions = {
#         'anger': anger_score,
#         'disgust': disgust_score,
#         'fear': fear_score,
#         'joy': joy_score,
#         'sadness': sadness_score
#     }
    
#     # Check if any emotion words were matched at all
#     if max(target_emotions.values()) == 0.0:
#         dominant_emotion = 'neutral'
#     else:
#         dominant_emotion = max(target_emotions, key=target_emotions.get)
    
#     # 6. Format the exact same output dictionary format as your previous code
#     result = {
#         'anger': anger_score,
#         'disgust': disgust_score,
#         'fear': fear_score,
#         'joy': joy_score,
#         'sadness': sadness_score,
#         'dominant_emotion': dominant_emotion
#     }
    
#     return result


# # import nltk
# # from nrclex import NRCLex

# # # Run these two lines just once to download the required components
# # nltk.download('punkt')
# # nltk.download('punkt_tab')

# # text_object = NRCLex("I love this technology")
# # print(text_object.affect_frequencies)
