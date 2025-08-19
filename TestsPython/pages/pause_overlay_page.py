from base.base_object import BaseObject
from alttester import By, AltObject


class PauseOverlayPage(BaseObject):
    def __init__(self, altdriver):
        BaseObject.__init__(self, altdriver)

    @property
    def resume_button(self) -> AltObject:
        return self.altdriver.wait_for_object(By.NAME, 'Resume', timeout=2)

    @property
    def main_menu_button(self) -> AltObject:
        return self.altdriver.wait_for_object(By.NAME, 'Exit', timeout=2)

    @property
    def title(self) -> AltObject:
        return self.altdriver.wait_for_object(By.PATH, '/UICamera/Game/PauseMenu/Text', timeout=2)

    def is_displayed(self) -> bool:
        if self.resume_button and self.main_menu_button and self.title:
            return True

    def press_resume(self) -> None:
        self.resume_button.tap()

    def press_main_menu(self) -> None:
        self.main_menu_button.tap()
