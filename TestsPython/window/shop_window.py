import time

from base.base_object import BaseObject
from alttester import By, AltObject, NotFoundException


from base.base_object import BaseObject
from alttester import By


class ShopWindow(BaseObject):
    def __init__(self, altdriver):
        super().__init__(altdriver)

    @property
    def window(self) -> AltObject:
        return self.altdriver.wait_for_object(By.PATH, "/Canvas/Background", timeout=2)

    @property
    def soft_coins(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "CoinsCounter")

    @property
    def hard_coins(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "PremiumCounter")

    @property
    def title(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "StoreTitle")

    @property
    def close_button(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "Button")

    @property
    def premium_button(self) -> AltObject:
        return self.window.find_object_from_object(By.PATH, "//Premium/Button")

    @property
    def items_button(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "Item")

    @property
    def characters_button(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "Character")

    @property
    def accessories_button(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "Accesories")

    @property
    def themes_button(self) -> AltObject:
        return self.window.find_object_from_object(By.NAME, "Themes")

    def is_displayed(self) -> bool:
        """ShopWindow виден"""
        return (
            self.window
            and self.title
            and self.soft_coins
            and self.hard_coins
            and self.items_button
            and self.characters_button
            and self.accessories_button
            and self.themes_button
        )

    def close(self) -> None:
        """Закрыть окно"""
        self.close_button.tap()

    def is_closed(self) -> bool:
        """Shop закрыт"""
        return not self.altdriver.find_objects(By.PATH, "/Canvas/Background")

    def get_soft_coin(self) -> int:
        return int(self.soft_coins.get_text())

    def get_hard_coin(self) -> int:
        return int(self.hard_coins.get_text())

    @property
    def items_path(self) -> str:
        return "//ItemsList/Container/ItemEntry(Clone)"

    @property
    def characters_path(self) -> str:
        return "//CharacterList/Container/ItemEntry(Clone)"

    @property
    def accessories_path(self) -> str:
        return "//CharacterAccessoriesList/Container/ItemEntry(Clone)"

    @property
    def themes_path(self) -> str:
        return "//ThemeList/Container/ItemEntry(Clone)"


class ProductEntry(BaseObject):
    """Один товар во вкладке магазина"""

    def __init__(self, altdriver, root):
        super().__init__(altdriver)
        self.root: AltObject = root  # AltObject ItemEntry(Clone)

    @property
    def name(self) -> str:
        return self.root.find_object_from_object(By.NAME, "Name").get_text()

    @property
    def soft_price(self) -> str:
        return self.root.find_object_from_object(By.PATH, "//PriceCoin/Amount").get_text()

    @property
    def hard_price(self) -> str | None:
        try:
            return self.root.find_object_from_object(By.PATH, "//PricePremium/Amount").get_text()
        except NotFoundException:
            return None

    @property
    def buy_button(self) -> AltObject:
        return self.root.find_object_from_object(By.NAME, "BuyButton")

    @property
    def counter(self) -> int:
        return int(self.root.find_object_from_object(By.NAME, "Count").get_text())

    def press_buy(self) -> None:
        """Купить предмет"""
        self.buy_button.tap()


class StoreTab(BaseObject):
    """Вкладка магазина (Items, Characters, Accessories, Themes)"""

    def __init__(self, altdriver, path: str):
        super().__init__(altdriver)
        self.root = path

    @property
    def get_all_items(self) -> list[ProductEntry]:
        """Возвращает все айтемы на вкладке"""
        items = self.altdriver.find_objects(By.PATH, self.root)
        return [ProductEntry(self.altdriver, item) for item in items]

    def get_item_by_name(self, name: str) -> ProductEntry | None:
        """Найти айтем по имени"""
        for entry in self.get_all_items:
            if entry.name == name:
                return entry
        return None
