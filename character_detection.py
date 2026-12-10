import re


def detect_characters(sentences):

    results = []

    male_names = [
        "राम", "श्याम", "राजा", "मोहन",
        "अर्जुन", "राहुल", "कृष्ण"
    ]

    female_names = [
        "सीता", "राधा", "गीता", "रीना",
        "पूजा", "लक्ष्मी", "मीरा"
    ]

    characters = set()

    for sentence in sentences:

        match = re.match(
            r'^([^:：]{1,30})[:：]\s*(.+)$',
            sentence
        )

        if match:
            speaker = match.group(1).strip()
            dialogue = match.group(2).strip()
            characters.add(speaker)
        else:
            speaker = "Narrator"
            dialogue = sentence

        if speaker in male_names:
            gender = "male"
        elif speaker in female_names:
            gender = "female"
        else:
            gender = "female" if speaker == "Narrator" else "male"

        results.append({
            "speaker": speaker,
            "dialogue": dialogue,
            "gender": gender
        })

    return results, sorted(characters)

