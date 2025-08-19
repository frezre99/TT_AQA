from enum import Enum


class AssemblyName(Enum):
    """Названия сборок Unity."""
    UI = "UnityEngine.UI"
    AUDIO = "UnityEngine.AudioModule"
    CORE = "UnityEngine.CoreModule"
    CSHARP = "Assembly-CSharp"
