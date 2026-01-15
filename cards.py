from dataclasses import dataclass


@dataclass
class VocabularyCard:
    """Vocabulary Card (use hiragana for word and english for translation)"""

    word: str
    translation: str
