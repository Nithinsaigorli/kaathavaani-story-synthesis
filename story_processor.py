import re


def process_story(story):
    """
    Divide a Hindi story into individual sentences.
    """

    story = story.strip()

    if not story:
        return []

    # Split using Hindi and English punctuation
    sentences = re.split(r'(?<=[।!?])\s+|[\n]+', story)

    # Remove empty sentences
    sentences = [
        sentence.strip()
        for sentence in sentences
        if sentence.strip()
    ]

    return sentences
