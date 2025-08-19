from base.base_object import BaseObject
from alttester import By, AltObject


class AboutPopup(BaseObject):
    def __init__(self, altdriver):
        super().__init__(altdriver)

    @property
    def popup(self) -> AltObject:
        return self.altdriver.wait_for_object(By.NAME, "AboutPopup", timeout=2)

    @property
    def title(self) -> AltObject:
        return self.popup.find_object_from_object(By.NAME, "TitleText")

    @property
    def back_button(self) -> AltObject:
        return self.popup.find_object_from_object(By.NAME, "BackButton")

    @property
    def about_unity_text(self) -> AltObject:
        return self.popup.find_object_from_object(By.NAME, "AboutUnityText")

    @property
    def visit_unity_button(self) -> AltObject:
        return self.popup.find_object_from_object(By.NAME, "VisitUnityButton")

    @property
    def about_gamechanger_text(self) -> AltObject:
        return self.popup.find_object_from_object(By.NAME, "AboutGameChangerText")

    @property
    def visit_gamechanger_button(self) -> AltObject:
        return self.popup.find_object_from_object(By.NAME, "VisitGameChangerButton")

    def is_displayed(self) -> bool:
        """AboutPopup виден"""
        return (
            self.popup
            and self.title
            and self.back_button
            and self.about_unity_text
            and self.visit_unity_button
            and self.about_gamechanger_text
            and self.visit_gamechanger_button
        )

    def is_closed(self) -> bool:
        """AboutPopup закрыт"""
        return not self.altdriver.find_objects(By.NAME, "AboutPopup")

    def close(self) -> None:
        """Закрыть AboutPopup"""
        self.back_button.tap()
