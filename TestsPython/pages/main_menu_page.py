from base.base_object import BaseObject
from alttester import By, AltObject


class MainMenuPage(BaseObject):

    def __init__(self, altdriver):
        BaseObject.__init__(self, altdriver)

    def load(self) -> None:
        self.altdriver.load_scene('Main')

    @property
    def store_button(self) -> AltObject:
        return self.altdriver.wait_for_object(By.NAME, 'StoreButton', timeout=2)
    
    @property
    def leader_board_button(self) -> AltObject:
        return self.altdriver.wait_for_object(By.NAME, 'OpenLeaderboard', timeout=2)

    @property
    def settings_button(self) -> AltObject:
        return self.altdriver.wait_for_object(By.NAME, 'SettingButton', timeout=2)

    @property
    def mission_button(self) -> AltObject:
        return self.altdriver.wait_for_object(By.NAME, 'MissionButton', timeout=2)

    @property
    def run_button(self) -> AltObject:   
        return self.altdriver.wait_for_object(By.NAME, 'StartButton', timeout=2)

    @property
    def character_name(self) -> AltObject:
        return self.altdriver.wait_for_object(By.NAME, 'CharName', timeout=2)

    @property
    def theme_name(self) -> AltObject:
        return self.altdriver.wait_for_object(By.NAME, 'ThemeZone', timeout=2)

    def is_displayed(self) -> bool:
        return self.store_button \
            and self.leader_board_button \
            and self.settings_button \
            and self.mission_button \
            and self.run_button \
            and self.character_name \
            and self.theme_name

    def press_run(self) -> None:
        self.run_button.tap()


