def get_prosody(emotion):

    prosody = {

        "happy": {
            "rate": "+30%",
            "pitch": "+25Hz",
            "volume": "+30%"
        },

        "sad": {
            "rate": "-25%",
            "pitch": "-15Hz",
            "volume": "-15%"
        },

        "angry": {
            "rate": "+60%",
            "pitch": "+50Hz",
            "volume": "+40%"
        },

        "fear": {
            "rate": "+15%",
            "pitch": "+20Hz",
            "volume": "+5%"
        },

        "neutral": {
            "rate": "+0%",
            "pitch": "+0Hz",
            "volume": "+0%"
        }
    }

    return prosody.get(
        emotion,
        prosody["neutral"]
    )
