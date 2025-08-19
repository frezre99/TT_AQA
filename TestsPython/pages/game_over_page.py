from alttester import By, AltObject
from base.base_object import BaseObject


class GameOverPage(BaseObject):

    @property
    def window(self) -> AltObject:
        return self.altdriver.wait_for_object(By.PATH, "/UICamera/GameOver")

    @property
    def run_button(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "RunButton")

    @property
    def leaderboard_button(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "OpenLeaderboard")

    @property
    def main_menu_button(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "Loadout")

    @property
    def missions_button(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "MissionsButton")

    @property
    def store_button(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "StoreButton")

    def is_displayed(self) -> bool:
        return (
            self.run_button
            and self.leaderboard_button
            and self.main_menu_button
            and self.missions_button
            and self.store_button
        )
