from base.base_object import BaseObject
from alttester import By, AltObject


class MissionPopup(BaseObject):
    def __init__(self, altdriver):
        super().__init__(altdriver)

    @property
    def popup(self) -> AltObject:
        return self.altdriver.wait_for_object(By.NAME, "MissionPopup", timeout=2)

    @property
    def title(self) -> AltObject:
        return self.popup.find_object_from_object(By.PATH, "//MissionBackground/Text")

    @property
    def mission_count(self) -> list[AltObject]:
        return self.altdriver.find_objects(By.NAME, "MissionEntry(Clone)")

    @property
    def missions_count(self) -> int:
        return len(self.mission_count)

    @property
    def close_button(self) -> AltObject:
        return self.popup.find_object_from_object(By.NAME, "CloseButton")

    def is_displayed(self) -> bool:
        """MissionPopup виден"""
        return self.popup and self.title and self.close_button

    def is_closed(self) -> bool:
        """MissionPopup закрыт"""
        return not self.altdriver.find_objects(By.NAME, "MissionPopup")

    def close(self) -> None:
        """Закрыть попап"""
        self.close_button.tap()
