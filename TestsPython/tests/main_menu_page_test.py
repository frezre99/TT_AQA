import pytest
from alttester import By

from pages.game_play_page import GamePlayPage
from pages.main_menu_page import MainMenuPage
from popup.about_popup import AboutPopup
from popup.confirm_popup import ConfirmPopup
from popup.mission_popup import MissionPopup
from popup.premium_shop_popup import PremiumShopPopup
from window.leaderboard_window import LeaderboardWindow
from window.settings_window import SettingsWindow
from window.shop_window import ShopWindow, StoreTab


@pytest.mark.main_menu
@pytest.mark.regression
class TestMainMenuPage:
    @pytest.fixture(autouse=True)
    def setup_method(self, altdriver):
        self.main_menu_page = MainMenuPage(altdriver)
        self.main_menu_page.load()
        self.game_play_page = GamePlayPage(altdriver)

    def test_main_menu_page_loaded_correctly(self):
        """Проверяет, что стартовая страница отображается корректно"""
        assert self.main_menu_page.is_displayed(), "Главное меню не отображается"

    def test_start_button_loads_main_menu(self):
        """Проверяет, что нажатие кнопки 'Run!' запускается игра"""
        self.main_menu_page.press_run()
        assert self.game_play_page.is_displayed(), "Игра не запустилась"

    def test_open_leaderboard_from_main_menu(self, altdriver):
        """Открывается Leaderboard из меню"""
        self.main_menu_page.leader_board_button.tap()
        lb = LeaderboardWindow(altdriver)
        assert lb.is_displayed(), "Leaderboard не открылся"

    def test_leaderboard_window_closes(self, altdriver):
        """Leaderboard закрывается по кнопке"""
        self.main_menu_page.leader_board_button.tap()
        lb = LeaderboardWindow(altdriver)
        assert lb.is_displayed(), "Leaderboard не открылся"

        lb.close()

        assert lb.is_closed(), "Leaderboard не закрылся"

    def test_open_shop_from_main_menu(self, altdriver):
        """Shop открывается из меню"""
        self.main_menu_page.store_button.tap()
        shop = ShopWindow(altdriver)

        assert shop.is_displayed(), "Shop не открылся"

    def test_shop_window_closes(self, altdriver):
        """Shop закрывается по кнопке"""
        self.main_menu_page.store_button.tap()
        shop = ShopWindow(altdriver)

        assert shop.is_displayed(), "Shop не открылся"

        shop.close()

        assert shop.is_closed(), "Магазин не закрылся"

    def test_shop_title_text_is_store(self, altdriver):
        """В шопе в заголовке отображается STORE"""
        self.main_menu_page.store_button.tap()
        shop = ShopWindow(altdriver)
        text = shop.title.get_text()
        assert text == "STORE", f"Неправильный заголовок: {text}"

    @pytest.mark.parametrize("expected_name, expected_coin_price, expected_premium_price", [
        ("Magnet", "750", None),
        ("x2", "750", None),
        ("Invincible", "1500", "5"),
        ("Life", "2000", "5"),
    ])
    def test_items_have_correct_prices(self, altdriver, expected_name, expected_coin_price, expected_premium_price):
        """Проверка имен и цен предметов во кладке ITEMS"""
        self.main_menu_page.store_button.tap()
        shop = ShopWindow(altdriver)
        assert shop.is_displayed(), "Магазин не открылся"

        items_tab = StoreTab(altdriver, path=shop.items_path)
        item = items_tab.get_item_by_name(expected_name)

        assert item is not None, f"Предмет {expected_name} не найден"
        assert item.name == expected_name, f"Неправильное имя: {item.name}"
        assert item.soft_price == expected_coin_price, f"Неправильная цена в монетах: {item.soft_price}"
        assert item.hard_price == expected_premium_price, f"Неправильная цена в премиуме: {item.hard_price}"

    @pytest.mark.parametrize("expected_name, expected_coin_price, expected_premium_price", [
        ("Rubbish Raccoon", "50000", "20"),
        ("Trash Cat", "0", None),
    ])
    def test_characters_have_correct_prices(self, altdriver, expected_name, expected_coin_price,
                                            expected_premium_price):
        """Проверка имен и цен персонажей во вкладке CHARACTERS"""
        self.main_menu_page.store_button.tap()
        shop = ShopWindow(altdriver)
        assert shop.is_displayed(), "Магазин не открылся"
        shop.characters_button.tap()

        characters_tab = StoreTab(altdriver, path=shop.characters_path)
        item = characters_tab.get_item_by_name(expected_name)

        assert item is not None, f"Предмет {expected_name} не найден"
        assert item.name == expected_name, f"Неправильное имя: {item.name}"
        assert item.soft_price == expected_coin_price, f"Неправильная цена в монетах: {item.soft_price}"
        assert item.hard_price == expected_premium_price, f"Неправильная цена в премиуме: {item.hard_price}"

    @pytest.mark.parametrize("index, expected_name, expected_coin_price, expected_premium_price", [
        (0, "Safety", "20000", "10"),
        (1, "Party Hat", "20000", "10"),
        (2, "Safety", "1500", "5"),
        (3, "Party Hat", "1500", "5"),
        (4, "Smart", "2000", "10"),
    ])
    def test_accessories_have_correct_prices(
            self, altdriver, index, expected_name, expected_coin_price, expected_premium_price
    ):
        """Проверка имен и цен аксессуаров во вкладке ACCESSORIES"""
        self.main_menu_page.store_button.tap()
        shop = ShopWindow(altdriver)
        assert shop.is_displayed(), "Магазин не открылся"
        shop.accessories_button.tap()

        altdriver.wait_for_object(By.PATH, shop.accessories_path, timeout=2)  # Ждем открытия вкладки
        accessories_tab = StoreTab(altdriver, path=shop.accessories_path)
        item = accessories_tab.get_all_items[index]

        assert item is not None, f"Предмет {expected_name} не найден"
        assert item.name == expected_name, f"Неправильное имя: {item.name}"
        assert item.soft_price == expected_coin_price, f"Неправильная цена в монетах: {item.soft_price}"
        assert item.hard_price == expected_premium_price, f"Неправильная цена в премиуме: {item.hard_price}"

    @pytest.mark.parametrize("expected_name, expected_coin_price, expected_premium_price", [
        ("Day", "0", None),
        ("NightTime", "1000", "15"),
    ])
    def test_themes_have_correct_prices(self, altdriver, expected_name, expected_coin_price, expected_premium_price):
        """Проверка имен и цен тем во вкладке THEMES"""
        self.main_menu_page.store_button.tap()
        shop = ShopWindow(altdriver)
        assert shop.is_displayed(), "Магазин не открылся"
        shop.themes_button.tap()

        themes_tab = StoreTab(altdriver, path=shop.themes_path)
        item = themes_tab.get_item_by_name(expected_name)

        assert item is not None, f"Предмет {expected_name} не найден"
        assert item.name == expected_name, f"Неправильное имя: {item.name}"
        assert item.soft_price == expected_coin_price, f"Неправильная цена в монетах: {item.soft_price}"
        assert item.hard_price == expected_premium_price, f"Неправильная цена в премиуме: {item.hard_price}"

    @pytest.mark.parametrize("expected_name, expected_coin_price, expected_premium_price", [
        ("Magnet", 750, None),
        ("x2", 750, None),
        ("Invincible", 1500, 5),
        ("Life", 2000, 5),
    ])
    def test_items_purchase_updates_balance_and_counter(
            self, altdriver, clear_progress, expected_name, expected_coin_price, expected_premium_price
    ):
        """Проверяет, что покупка предметов списывает валюту и увеличивает счётчик"""
        self.main_menu_page.store_button.tap()
        shop = ShopWindow(altdriver)
        assert shop.is_displayed(), "Магазин не открылся"
        shop.title.tap()
        shop.items_button.tap()  # Чтобы обновилась страница и кнопки стали кликабельны после чита на монеты

        items_tab = StoreTab(altdriver, path=shop.items_path)
        item = items_tab.get_item_by_name(expected_name)

        soft_coins = shop.get_soft_coin()
        hard_coins = shop.get_hard_coin()
        counter = item.counter

        item.press_buy()

        if expected_coin_price:
            assert shop.get_soft_coin() == soft_coins - expected_coin_price, "Монеты не списались"
        if expected_premium_price:
            assert shop.get_hard_coin() == hard_coins - expected_premium_price, "Премиум не списался"

        assert item.counter == counter + 1, "Счётчик не увеличился"

    def test_purchase_rubbish_raccoon(self, altdriver, clear_progress):
        """Проверяет покупку персонажа Rubbish Raccoon"""
        self.main_menu_page.store_button.tap()
        shop = ShopWindow(altdriver)
        assert shop.is_displayed(), "Магазин не открылся"
        shop.title.tap()
        shop.characters_button.tap()

        characters_tab = StoreTab(altdriver, path=shop.characters_path)
        item = characters_tab.get_item_by_name("Rubbish Raccoon")

        soft_coins = shop.get_soft_coin()
        hard_coins = shop.get_hard_coin()

        item.press_buy()

        assert shop.get_soft_coin() == soft_coins - 50000, "Монеты не списались"
        assert shop.get_hard_coin() == hard_coins - 20, "Премиум не списался"

    @pytest.mark.parametrize("index, expected_name, expected_coin_price, expected_premium_price", [
        (0, "Safety", 20000, 10),  # Rubbish Raccoon
        (1, "Party Hat", 20000, 10),
        (2, "Safety", 1500, 5),  # Trash Cat
        (3, "Party Hat", 1500, 5),
        (4, "Smart", 2000, 10),
    ])
    def test_purchase_accessories(
            self, altdriver, clear_progress, index, expected_name, expected_coin_price, expected_premium_price
    ):
        """Проверяет покупку аксессуаров для персонажей"""
        self.main_menu_page.store_button.tap()
        shop = ShopWindow(altdriver)
        shop.title.tap()
        assert shop.is_displayed(), "Магазин не открылся"
        shop.accessories_button.tap()

        altdriver.wait_for_object(By.PATH, shop.accessories_path, timeout=2)
        accessories_tab = StoreTab(altdriver, path=shop.accessories_path)

        item = accessories_tab.get_all_items[index]
        assert item.name == expected_name, f"Неправильное имя: {item.name}"

        soft_coins = shop.get_soft_coin()
        hard_coins = shop.get_hard_coin()

        item.press_buy()

        assert shop.get_soft_coin() == soft_coins - expected_coin_price, "Монеты не списались"
        assert shop.get_hard_coin() == hard_coins - expected_premium_price, "Премиум не списался"

    def test_purchase_nighttime_theme(self, altdriver, clear_progress):
        """Проверяет покупку темы NightTime"""
        self.main_menu_page.store_button.tap()
        shop = ShopWindow(altdriver)
        assert shop.is_displayed(), "Магазин не открылся"
        shop.title.tap()
        shop.themes_button.tap()

        themes_tab = StoreTab(altdriver, path=shop.themes_path)
        item = themes_tab.get_item_by_name("NightTime")

        soft_coins = shop.get_soft_coin()
        hard_coins = shop.get_hard_coin()

        item.press_buy()

        assert shop.get_soft_coin() == soft_coins - 1000, "софт монеты не списались"
        assert shop.get_hard_coin() == hard_coins - 15, "хард монеты не списались"

    def test_premium_popup_opens(self, altdriver):
        """Проверка открытия PremiumShopPopup при тапе по кнопке докупки валюты"""
        self.main_menu_page.store_button.tap()
        shop = ShopWindow(altdriver)
        assert shop.is_displayed(), "Магазин не открылся"

        shop.premium_button.tap()
        popup = PremiumShopPopup(altdriver)

        assert popup.is_displayed(), "PremiumShopPopup не открылся"

    def test_premium_popup_closes_and_shop_is_clickable(self, altdriver):
        """Проверка закрытия PremiumShopPopup и кликабельности магазина"""
        self.main_menu_page.store_button.tap()
        shop = ShopWindow(altdriver)
        assert shop.is_displayed(), "Магазин не открылся"

        shop.premium_button.tap()
        popup = PremiumShopPopup(altdriver)
        assert popup.is_displayed(), "PremiumShopPopup не открылся"

        popup.close()
        assert popup.is_closed(), "PremiumShopPopup не закрылся"

        shop.close_button.tap()
        assert shop.is_closed(), "Магазин не закрылся"

    def test_mission_button_opens_popup(self, altdriver):
        """Проверка, что по кнопке Missions открывается MissionPopup"""
        self.main_menu_page.mission_button.tap()

        assert MissionPopup(altdriver).is_displayed(), "MissionPopup не открылся"

    def test_mission_count_is_two(self, altdriver):
        """Проверка, что в MissionPopup отображается 2 миссии"""
        self.main_menu_page.mission_button.tap()

        popup = MissionPopup(altdriver)
        assert popup.is_displayed(), "Попап не открылся"
        assert popup.missions_count == 2, "Неправильное количество миссий"

    def test_close_mission_popup(self, altdriver):
        """Проверка, что MissionPopup закрывается по кнопке"""
        self.main_menu_page.mission_button.tap()

        popup = MissionPopup(altdriver)
        assert popup.is_displayed(), "Попап не открылся"
        popup.close_button.tap()

        assert popup.is_closed(), "MissionPopup не закрылся"

    def test_settings_window_opens_and_closes(self, altdriver):
        """Проверка, что окно Settings открывается и закрывается"""
        self.main_menu_page.settings_button.tap()

        settings = SettingsWindow(altdriver)
        assert settings.is_displayed(), "Settings не открылось"

        settings.close()
        assert settings.is_closed(), "Settings не закрылось"

    def test_about_popup_opens_and_closes(self, altdriver):
        """Проверка, что в Settings открывается и закрывается AboutPopup"""
        self.main_menu_page.settings_button.tap()

        settings = SettingsWindow(altdriver)
        settings.about_button.tap()

        about = AboutPopup(altdriver)
        assert about.is_displayed(), "AboutPopup не открылся"

        about.close()
        assert about.is_closed(), "AboutPopup не закрылся"

    def test_confirm_popup_opens_and_closes(self, altdriver):
        """Проверка, что в Settings открывается и закрывается ConfirmPopup"""
        self.main_menu_page.settings_button.tap()

        settings = SettingsWindow(altdriver)
        assert settings.is_displayed(), "Настройки не открылись"
        settings.delete_data_button.tap()

        confirm = ConfirmPopup(altdriver)
        assert confirm.is_displayed(), "ConfirmPopup не открылся"

        confirm.no_button.tap()
        assert confirm.is_closed(), "ConfirmPopup не закрылся"

    def test_confirm_yes_resets_balance(self, altdriver):
        """Проверка, что при подтверждении YES баланс обнуляется"""
        self.main_menu_page.store_button.tap()
        shop = ShopWindow(altdriver)
        assert shop.is_displayed(), "Магазин не открылся"
        shop.title.tap()
        soft_before = shop.get_soft_coin()
        hard_before = shop.get_hard_coin()
        shop.close()
        assert shop.is_closed(), "Магазин не закрылся"

        assert soft_before > 0 and hard_before > 0, "Чит не сработал"

        self.main_menu_page.settings_button.tap()
        settings = SettingsWindow(altdriver)
        assert settings.is_displayed(), "Настройки не открылись"
        settings.delete_data_button.tap()

        confirm = ConfirmPopup(altdriver)
        assert confirm.is_displayed(), "Подтверждение не открылось"
        confirm.yes_button.tap()
        assert confirm.is_closed(), "Подтверждение не закрылось"

        self.main_menu_page.store_button.tap()
        shop = ShopWindow(altdriver)
        assert shop.get_soft_coin() == 0, "Монеты не обнулились"
        assert shop.get_hard_coin() == 0, "Премиум не обнулился"

    def test_confirm_no_keeps_balance(self, altdriver):
        """Проверка, что при отказе NO баланс не изменяется"""
        self.main_menu_page.store_button.tap()
        shop = ShopWindow(altdriver)
        assert shop.is_displayed(), "Магазин не открылся"
        shop.title.tap()
        soft_before = shop.get_soft_coin()
        hard_before = shop.get_hard_coin()
        shop.close()
        assert shop.is_closed(), "Магазин не закрылся"

        self.main_menu_page.settings_button.tap()
        settings = SettingsWindow(altdriver)
        assert settings.is_displayed(), "Настройки не открылись"
        settings.delete_data_button.tap()

        confirm = ConfirmPopup(altdriver)
        assert confirm.is_displayed(), "Подтверждение не открылось"
        confirm.no_button.tap()
        assert confirm.is_closed(), "Подтверждение не закрылось"

        self.main_menu_page.store_button.tap()
        shop = ShopWindow(altdriver)
        assert shop.get_soft_coin() == soft_before, "Монеты изменились"
        assert shop.get_hard_coin() == hard_before, "Премиум изменился"
