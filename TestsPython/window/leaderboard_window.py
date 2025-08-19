from base.base_object import BaseObject
from alttester import By, AltObject


class LeaderboardWindow(BaseObject):
    def __init__(self, altdriver):
        super().__init__(altdriver)

    @property
    def window(self) -> AltObject:
        return self.altdriver.wait_for_object(By.NAME, "Leaderboard", timeout=2)

    @property
    def title(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "Text")

    @property
    def close_button(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "Button")

    def is_displayed(self) -> bool:
        """Окно Leaderboard видно"""
        return self.window and self.title and self.close_button

    def is_closed(self) -> bool:
        """Окно Leaderboard закрыто"""
        return not self.altdriver.find_objects(By.NAME, "Leaderboard")

    def close(self) -> None:
        """Закрыть окно"""
        self.close_button.tap()
