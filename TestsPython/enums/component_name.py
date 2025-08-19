from enum import Enum


class ComponentName(Enum):
    """Названия Unity компонентов"""
    IMAGE = "UnityEngine.UI.Image"
    BUTTON = "UnityEngine.UI.Button"
    AUDIO_SOURCE = "UnityEngine.AudioSource"
    TRANSFORM = "UnityEngine.Transform"
    GAME_OBJECT = "GameObject"
    MUSIC_PLAYER_SCRIPT = "MusicPlayer"
    OPEN_URL_SCRIPT = "OpenURL"
    CHARACTER_INPUT_CONTROLLER = "CharacterInputController"
    GAME_STATE = "GameState"
