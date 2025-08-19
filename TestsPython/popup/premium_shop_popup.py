from base.base_object import BaseObject
from alttester import By, AltObject


class PremiumShopPopup(BaseObject):
    def __init__(self, altdriver):
        super().__init__(altdriver)

    @property
    def popup(self) -> AltObject:
        return self.altdriver.wait_for_object(By.NAME, "IAPPopup", timeout=2)

    @property
    def close_button(self) -> AltObject:
        return self.popup.find_object_from_object(By.NAME, "Close")

    @property
    def entry_10(self) -> AltObject:
        return self.popup.find_object_from_object(By.NAME, "10_entry")

    @property
    def entry_50(self) -> AltObject:
        return self.popup.find_object_from_object(By.NAME, "50_entry")

    @property
    def entry_100(self) -> AltObject:
        return self.popup.find_object_from_object(By.NAME, "100_entry")

    @property
    def premium_text(self) -> AltObject:
        return self.popup.find_object_from_object(By.NAME, "PremiumText")

    def is_displayed(self) -> bool:
        """PremiumShopPopup виден"""
        return (
            self.popup
            and self.close_button
            and self.entry_10
            and self.entry_50
            and self.entry_100
        )

    def is_closed(self) -> bool:
        """PremiumShopPopup закрыт"""
        return not self.altdriver.find_objects(By.NAME, "IAPPopup")

    def close(self) -> None:
        """Закрыть попап"""
        self.close_button.tap()
