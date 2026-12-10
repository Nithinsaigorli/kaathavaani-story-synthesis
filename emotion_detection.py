def detect_emotion(sentence):

    emotions = {
        "happy": [
            "खुश", "प्रसन्न", "अच्छा",
            "वाह", "मज़ा", "सुंदर", "हँसी"
        ],

        "sad": [
            "दुख", "दुखी", "रोना",
            "आंसू", "अकेला", "उदास"
        ],

        "angry": [
            "गुस्सा", "क्रोध", "नाराज",
            "चिल्लाया", "बदला"
        ],

        "fear": [
            "डर", "भय", "डर गया",
            "डर गई", "खतरा", "बचाओ"
        ]
    }

    text = sentence.lower()

    for emotion, keywords in emotions.items():

        for word in keywords:

            if word in text:
                return emotion

    return "neutral"
