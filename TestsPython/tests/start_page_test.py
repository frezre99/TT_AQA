import pytest
from pages.start_page import StartPage
from pages.main_menu_page import MainMenuPage
from enums.component_name import ComponentName
from enums.assembly import AssemblyName


@pytest.mark.start_page
@pytest.mark.regression
class TestStartPage:
    @pytest.fixture(autouse=True)
    def setup_method(self, altdriver):
        self.start_page = StartPage(altdriver)
        self.start_page.load()
        self.main_menu_page = MainMenuPage(altdriver)
        self.start_button = self.start_page.start_button
        self.unity_url_button = self.start_page.unity_url_button

    def test_start_page_loaded_correctly(self):
        """Проверяет, что стартовая страница отображается корректно"""
        assert self.start_page.is_displayed(), "Стартовая страница не отображается"

    def test_start_button_loads_main_menu(self):
        """Проверяет, что нажатие кнопки 'Start' открывает главное меню"""
        self.start_page.press_start()
        assert self.main_menu_page.is_displayed(), "Главное меню не открылось"

    def test_start_button_image_component_enabled(self):
        """На кнопке Start включён компонент Image"""
        is_enabled = self.start_button.get_component_property(
            ComponentName.IMAGE.value, "enabled", AssemblyName.UI.value
        )
        assert is_enabled, "Компонент Image не включён"

    def test_start_button_image_sprite_is_correct(self):
        """У кнопки Start задан правильный спрайт (StartButton)"""
        sprite_name = self.start_button.get_component_property(
            ComponentName.IMAGE.value, "sprite.name", AssemblyName.UI.value
        )
        assert sprite_name == "StartButton", "Неправильный спрайт кнопки Start"

    def test_start_button_pressed_sprite_is_correct(self):
        """У кнопки Start задан правильный спрайт для нажатия (StartButtonPressed)"""
        sprite_name = self.start_button.get_component_property(
            ComponentName.BUTTON.value, "spriteState.pressedSprite.name", AssemblyName.UI.value
        )
        assert sprite_name == "StartButtonPressed", "Неправильный спрайт нажатия"

    def test_start_button_audio_source_is_enabled(self):
        """У кнопки Start компонент AudioSource включён"""
        is_enabled = self.start_button.get_component_property(
            ComponentName.AUDIO_SOURCE.value, "enabled", AssemblyName.AUDIO.value
        )
        assert is_enabled, "AudioSource не включён"

    def test_start_button_audio_clip_is_correct(self):
        """У кнопки Start выбран правильный аудиоклип (ButtonPresses)"""
        clip_name = self.start_button.get_component_property(
            ComponentName.AUDIO_SOURCE.value, "clip.name", AssemblyName.AUDIO.value
        )
        assert clip_name == "ButtonPresses", "Неправильный аудиоклип"

    def test_start_text_is_present(self):
        """Текст на кнопке Start активен в иерархии"""
        assert self.start_page.start_text, "StartText не найден или не активен в иерархии"

    def test_start_button_has_text_start(self):
        """На кнопке Start отображается текст 'START'"""
        actual_text = self.start_page.get_start_button_text()
        assert actual_text == "START", "Неправильный текст на кнопке"

    def test_logo_image_component_enabled(self):
        """У LogoImage включён компонент Image"""
        is_enabled = self.start_page.logo_image.get_component_property(
            ComponentName.IMAGE.value, "enabled", AssemblyName.UI.value
        )
        assert is_enabled, "Компонент Image не включён у логотипа"

    def test_logo_image_sprite_is_correct(self):
        """У LogoImage выбран правильный спрайт (Logo)"""
        sprite_name = self.start_page.logo_image.get_component_property(
            ComponentName.IMAGE.value, "sprite.name", AssemblyName.UI.value
        )
        assert sprite_name == "Logo", "Неправильный спрайт логотипа"

    def test_unity_url_button_is_interactable(self):
        """Кнопка UnityURLButton интерактивна"""
        interactable = self.unity_url_button.get_component_property(
            ComponentName.BUTTON.value, "interactable", AssemblyName.UI.value
        )
        assert interactable, "Кнопка Unity URL не интерактивна"

    def test_unity_url_button_image_component_enabled(self):
        """У UnityURLButton включён компонент Image"""
        is_enabled = self.unity_url_button.get_component_property(
            ComponentName.IMAGE.value, "enabled", AssemblyName.UI.value
        )
        assert is_enabled, "Компонент Image не включён у Unity URL"

    def test_unity_url_button_sprite_is_correct(self):
        """У UnityURLButton выбран правильный спрайт (Unity)"""
        sprite_name = self.unity_url_button.get_component_property(
            ComponentName.IMAGE.value, "sprite.name", AssemblyName.UI.value
        )
        assert sprite_name == "Unity", "Неправильный спрайт Unity URL"

    def test_open_url_script_website_address(self):
        """У скрипта OpenURL на кнопке UnityURLButton указан правильный адрес"""
        actual_url = self.unity_url_button.get_component_property(
            ComponentName.OPEN_URL_SCRIPT.value, "websiteAddress", AssemblyName.CSHARP.value
        )
        assert actual_url == "https://unity3d.com/learn", "Неправильный URL адрес"

    def test_menu_environment_is_present(self):
        """MenuEnvironment активен в иерархии"""
        assert self.start_page.menu_environment, "MenuEnvironment не найден"

    def test_menu_environment_children_count_is_25(self):
        """У MenuEnvironment не меньше 25 дочерних объектов"""
        assert len(self.start_page.menu_environment_children) >= 25, "Мало дочерних объектов"

    def test_menu_animation_is_present(self):
        """Объект MenuAnimation существует и активен в иерархии"""
        assert self.start_page.menu_animation, "MenuAnimation не найден"

    def test_menu_animation_all_children_are_active(self):
        """Все дочерние объекты MenuAnimation активны"""
        children = self.start_page.menu_animation_children
        assert children, "У MenUAnimation не найдено вложенных объектов"

        for child in children:
            is_active = child.get_component_property(
                ComponentName.TRANSFORM.value,
                "gameObject.activeSelf",
                AssemblyName.CORE.value
            )
            assert is_active, f"Объект '{child.name}' должен быть активен, но получено {is_active}"

    def test_music_player_is_present(self):
        """Объект MusicPlayer существует и активен в иерархии"""
        assert self.start_page.music_player, "MusicPlayer не найден"

    def test_music_player_clip_is_menu_theme(self):
        """У MusicPlayer установлен правильный аудиоклип MenuTheme"""
        clip_name = self.start_page.music_player.get_component_property(
            ComponentName.AUDIO_SOURCE.value, "clip.name", AssemblyName.AUDIO.value
        )
        assert clip_name == "MenuTheme", "Неправильный аудиоклип меню"

    def test_music_player_loop_enabled(self):
        """У MusicPlayer включена опция Loop"""
        is_looping = self.start_page.music_player.get_component_property(
            ComponentName.AUDIO_SOURCE.value, "loop", AssemblyName.AUDIO.value
        )
        assert is_looping, "Loop не включён"

    def test_music_player_mixer_is_mainmix(self):
        """В скрипте MusicPlayer выбран правильный Mixer (MainMix)"""
        mixer_name = self.start_page.music_player.get_component_property(
            ComponentName.MUSIC_PLAYER_SCRIPT.value, "mixer.name", AssemblyName.CSHARP.value
        )
        assert mixer_name == "MainMix", "Неправильный Mixer"
