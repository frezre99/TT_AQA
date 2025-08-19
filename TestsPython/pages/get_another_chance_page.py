from base.base_object import BaseObject
from alttester import By, AltObject


class GetAnotherChancePage(BaseObject):
    def __init__(self, altdriver):
        BaseObject.__init__(self, altdriver)
        
    @property
    def game_over_button(self) -> AltObject:
        return self.altdriver.wait_for_object(By.NAME, "GameOver", timeout=2)

    @property
    def premium_button(self) -> AltObject:
        return self.altdriver.wait_for_object(By.NAME, "Premium Button", timeout=2)

    @property
    def available_currency(self) -> int:
        return int(self.altdriver.wait_for_object(By.NAME, "PremiumOwnCount", timeout=2).get_text())

    def is_displayed(self) -> bool:
        if self.game_over_button and self.premium_button:
            return True

    def press_game_over(self) -> None:
        self.game_over_button.tap()

    def press_premium_button(self) -> None:
        self.premium_button.tap()
