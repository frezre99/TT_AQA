from base.base_object import BaseObject
from alttester import By, AltObject


class StartPage(BaseObject):
    def __init__(self, altdriver):
        BaseObject.__init__(self, altdriver)

    def load(self) -> None:
        self.altdriver.load_scene('Start')

    @property
    def start_button(self) -> AltObject:
        return self.altdriver.find_object(By.NAME, 'StartButton')

    @property
    def start_text(self) -> AltObject:
        return self.altdriver.find_object(By.NAME, 'StartText')

    @property
    def logo_image(self) -> AltObject:
        return self.altdriver.find_object(By.NAME, 'LogoImage')

    @property
    def unity_url_button(self) -> AltObject:
        return self.altdriver.find_object(By.NAME, 'UnityURLButton')

    @property
    def unity_url_background(self) -> AltObject:
        return self.altdriver.find_object(By.NAME, 'UnityURLBackground')

    @property
    def main_camera(self) -> AltObject:
        return self.altdriver.find_object(By.NAME, 'Main Camera')

    @property
    def menu_environment(self) -> AltObject:
        return self.altdriver.find_object(By.NAME, 'MenuEnvironment')

    @property
    def menu_animation(self) -> AltObject:
        return self.altdriver.find_object(By.NAME, 'MenUAnimation')

    @property
    def music_player(self) -> AltObject:
        return self.altdriver.find_object(By.NAME, "MusicPlayer")

    @property
    def canvas(self) -> AltObject:
        return self.altdriver.find_object(By.NAME, "Canvas")

    @property
    def menu_environment_children(self) -> list[AltObject]:
        """Возвращает всех вложенных объектов внутр MenuEnvironment"""
        return self.altdriver.find_objects_which_contain(By.PATH, "/MenuEnvironment/*")

    @property
    def menu_animation_children(self) -> list[AltObject]:
        """Возвращает всех вложенных объектов внутри MenUAnimation"""
        return self.altdriver.find_objects(By.PATH, "/MenUAnimation/*")

    def is_displayed(self) -> bool:
        if self.start_button and self.start_text and self.logo_image and self.unity_url_button:
            return True

    def press_start(self) -> None:
        self.start_button.tap()

    def get_start_button_text(self) -> str:
        return self.start_text.get_text()
