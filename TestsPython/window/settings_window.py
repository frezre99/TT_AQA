from base.base_object import BaseObject
from alttester import By, AltObject


class SettingsWindow(BaseObject):
    def __init__(self, altdriver):
        super().__init__(altdriver)

    @property
    def window(self) -> AltObject:
        return self.altdriver.wait_for_object(By.NAME, "SettingPopup", timeout=2)

    @property
    def title(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "Title")

    @property
    def close_button(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "CloseButton")

    @property
    def master_slider(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "MasterSlider")

    @property
    def music_slider(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "MusicSlider")

    @property
    def sfx_slider(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "MasterSFXSlider")

    @property
    def delete_data_button(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "DeleteData")

    @property
    def about_button(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "About")

    def is_displayed(self) -> bool:
        """Settings виден"""
        return (
            self.window
            and self.title
            and self.close_button
            and self.master_slider
            and self.music_slider
            and self.sfx_slider
            and self.delete_data_button
            and self.about_button
        )

    def is_closed(self) -> bool:
        """Settings закрыт"""
        return not self.altdriver.find_objects(By.NAME, "SettingPopup")

    def close(self) -> None:
        """Закрыть окно"""
        self.close_button.tap()
