from base.base_object import BaseObject
from alttester import By, AltObject


class ConfirmPopup(BaseObject):
    def __init__(self, altdriver):
        super().__init__(altdriver)

    @property
    def popup(self) -> AltObject:
        return self.altdriver.wait_for_object(By.NAME, "ConfirmPopup", timeout=2)

    @property
    def title(self) -> AltObject:
        return self.popup.find_object_from_object(By.NAME, "TitleText")

    @property
    def query(self) -> AltObject:
        return self.popup.find_object_from_object(By.NAME, "QueryText")

    @property
    def yes_button(self) -> AltObject:
        return self.popup.find_object_from_object(By.NAME, "YESButton")

    @property
    def no_button(self) -> AltObject:
        return self.popup.find_object_from_object(By.NAME, "NOButton")

    def is_displayed(self) -> bool:
        """ConfirmPopup виден"""
        return (
            self.popup
            and self.title
            and self.query
            and self.yes_button
            and self.no_button
        )

    def is_closed(self) -> bool:
        """ConfirmPopup закрыт"""
        return not self.altdriver.find_objects(By.NAME, "ConfirmPopup")
