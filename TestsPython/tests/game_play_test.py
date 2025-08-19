import time

from pages.game_over_page import GameOverPage
from pages.main_menu_page import MainMenuPage
from pages.game_play_page import GamePlayPage
from pages.pause_overlay_page import PauseOverlayPage
from pages.get_another_chance_page import GetAnotherChancePage
import pytest

from popup.mission_popup import MissionPopup
from window.leaderboard_window import LeaderboardWindow
from window.shop_window import ShopWindow
from enums.assembly import AssemblyName
from enums.component_name import ComponentName


@pytest.mark.game_play
@pytest.mark.regression
class TestGamePlay:

    @pytest.fixture(autouse=False)
    def before_and_after_test(self, altdriver):
        # setUp
        self.main_menu_page = MainMenuPage(altdriver)
        self.main_menu_page.load()
        self.main_menu_page.press_run()
        print("done sleeping")
        self.game_play_page = GamePlayPage(altdriver)
        self.game_play_page.is_displayed()
        self.pause_overlay_page = PauseOverlayPage(altdriver)
        self.get_another_chance_page = GetAnotherChancePage(altdriver)

        yield
        # tearDown
        self.main_menu_page.load()

    def test_game_play_page_displayed_correctly(self, before_and_after_test):
        """Проверяет, что экран игры отображается корректно"""
        assert self.game_play_page.is_displayed(), "Экран игры не отображается"

    def test_game_can_be_paused_and_resumed(self, before_and_after_test):
        """Проверяет, что игру можно поставить на паузу и возобновить"""
        self.game_play_page.press_pause()
        assert self.pause_overlay_page.is_displayed(), "Меню паузы не открылось"
        self.pause_overlay_page.press_resume()
        assert self.game_play_page.is_displayed(), "Игра не возобновилась"

    def test_game_can_be_paused_and_stopped(self, before_and_after_test):
        """Проверяет, что из паузы можно выйти в главное меню"""
        self.game_play_page.press_pause()
        self.pause_overlay_page.press_main_menu()
        assert self.main_menu_page.is_displayed(), "Главное меню не открылось"

    def test_avoiding_obstacles(self, before_and_after_test):
        """Проверяет, что персонаж может успешно обходить препятствия"""
        self.game_play_page.avoid_obstacles(5)
        lives = self.game_play_page.get_current_life()
        assert lives > 0, "Персонаж потерял все жизни"

    def test_player_dies_when_obstacles_not_avoided(self, before_and_after_test):
        """Проверяет, что при столкновении с препятствиями появляется экран второго шанса"""
        timeout = 10
        while timeout > 0:
            try:
                self.get_another_chance_page.is_displayed()
                break
            except:
                timeout -= 1
        assert self.get_another_chance_page.is_displayed(), "Экран второго шанса не появился"

    def test_premium_button_disabled_when_no_currency(self, clear_progress, before_and_after_test):
        """Проверяет, что кнопка премиум неактивна без валюты"""
        self.game_play_page.open_game_over_popup()
        assert self.get_another_chance_page.is_displayed(), "Экран второго шанса не открылся"

        interactable = self.get_another_chance_page.premium_button.get_component_property(
            ComponentName.BUTTON.value,
            "interactable",
            AssemblyName.UI.value
        )
        assert interactable is False, "Кнопка Премиум должна быть неактивна без валюты"

    def test_revive_with_soft_currency(self, altdriver):
        """Проверяет возможность воскрешения за монеты"""
        main_menu = MainMenuPage(altdriver)
        main_menu.load()
        assert main_menu.is_displayed(), "Главное меню не открылось"

        main_menu.store_button.tap()
        shop = ShopWindow(altdriver)
        assert shop.is_displayed(), "Магазин не открылся"

        shop.title.tap()
        shop.close_button.tap()
        assert shop.is_closed(), "Магазин не закрылся"

        main_menu.run_button.tap()
        game = GamePlayPage(altdriver)
        assert game.is_displayed(), "Игра не запустилась"

        game.open_game_over_popup()
        get_another_chance_page = GetAnotherChancePage(altdriver)
        assert get_another_chance_page.is_displayed(), "Экран второго шанса не открылся"

        interactable = get_another_chance_page.premium_button.get_component_property(
            ComponentName.BUTTON.value,
            "interactable",
            AssemblyName.UI.value
        )
        assert interactable is True, "Кнопка Премиум должна быть кликабельна"

        get_another_chance_page.premium_button.tap()

        assert game.get_current_life() == 1, "Игра не продолжилась после второго шанса"

    def test_game_over_window_displayed(self, altdriver, before_and_after_test):
        """Проверяет, что окно Game Over отображается после проигрыша"""
        self.game_play_page.force_game_over()

        game_over = GameOverPage(altdriver)
        assert game_over.is_displayed(), "Окно Game Over не открылось"

    def test_run_button_clickable(self, altdriver, before_and_after_test):
        """Проверяет, что кнопка Run в окне Game Over запускает новую игру"""
        self.game_play_page.force_game_over()
        game_over = GameOverPage(altdriver)
        game_over.run_button.tap()

        assert GamePlayPage(altdriver).is_displayed(), "Игра не запустилась после нажатия Run"

    def test_leaderboard_button_clickable(self, altdriver, before_and_after_test):
        """Проверяет, что кнопка Leaderboard в Game Over открывает таблицу лидеров"""
        self.game_play_page.force_game_over()
        game_over = GameOverPage(altdriver)
        game_over.leaderboard_button.tap()

        assert LeaderboardWindow(altdriver).is_displayed(), "Окно Leaderboard не открылось"

    def test_loadout_button_clickable(self, altdriver, before_and_after_test):
        """Проверяет, что кнопка Loadout в Game Over возвращает в главное меню"""
        self.game_play_page.force_game_over()
        game_over = GameOverPage(altdriver)
        game_over.main_menu_button.tap()

        assert self.main_menu_page.is_displayed(), "Главное меню не открылось после Loadout"

    def test_missions_button_clickable(self, altdriver, before_and_after_test):
        """Проверяет, что кнопка Missions в Game Over открывает окно миссий"""
        self.game_play_page.force_game_over()
        game_over = GameOverPage(altdriver)
        game_over.missions_button.tap()

        assert MissionPopup(altdriver).is_displayed(), "Окно Missions не открылось"

    def test_store_button_clickable(self, altdriver, before_and_after_test):
        """Проверяет, что кнопка Store в Game Over открывает магазин"""
        self.game_play_page.force_game_over()
        game_over = GameOverPage(altdriver)
        game_over.store_button.tap()

        assert ShopWindow(altdriver).is_displayed(), "Окно Store не открылось"

    def test_player_has_three_lives_on_start(self, altdriver):
        """Проверяет, что на старте игры у персонажа 3 жизни"""
        main_menu = MainMenuPage(altdriver)
        main_menu.load()
        main_menu.press_run()

        game_play = GamePlayPage(altdriver)
        lives = game_play.get_current_life()

        assert lives == 3, "На старте игры должно быть 3 жизни"

    def test_move_left_once(self, before_and_after_test):
        """Проверяет, что персонаж может двигаться влево"""
        time.sleep(5)  # Ждем старта игры
        start_pos = self.game_play_page.get_player_coordinates()
        self.game_play_page.move_left()
        time.sleep(0.5)  # ждём пока завершится анимация

        new_pos = self.game_play_page.get_player_coordinates()
        assert new_pos["x"] < start_pos["x"], "Персонаж не сместился влево"

    def test_move_right_once(self, before_and_after_test):
        """Проверяет, что персонаж может двигаться вправо"""
        time.sleep(5)  # Ждем старта игры
        start_pos = self.game_play_page.get_player_coordinates()
        self.game_play_page.move_right()
        time.sleep(0.5)

        new_pos = self.game_play_page.get_player_coordinates()
        assert new_pos["x"] > start_pos["x"], "Персонаж не сместился вправо"

    def test_double_move_left_does_not_exceed_lane(self, before_and_after_test):
        """Проверяет, что двойное движение влево не выходит за границы полосы"""
        time.sleep(5)  # Ждем старта игры
        start_pos = self.game_play_page.get_player_coordinates()
        self.game_play_page.move_left()
        time.sleep(0.5)
        first_pos = self.game_play_page.get_player_coordinates()

        self.game_play_page.move_left()
        time.sleep(0.5)
        second_pos = self.game_play_page.get_player_coordinates()

        assert first_pos["x"] == second_pos["x"], "Персонаж ушёл дальше левой полосы"
        assert first_pos["x"] < start_pos["x"], "Персонаж не сместился влево при первом движении"

    def test_double_move_right_does_not_exceed_lane(self, before_and_after_test):
        """Проверяет, что двойное движение вправо не выходит за границы полосы"""
        time.sleep(5)  # Ждем старта игры
        start_pos = self.game_play_page.get_player_coordinates()
        self.game_play_page.move_right()
        time.sleep(0.5)
        first_pos = self.game_play_page.get_player_coordinates()

        self.game_play_page.move_right()
        time.sleep(0.5)
        second_pos = self.game_play_page.get_player_coordinates()

        assert first_pos["x"] == second_pos["x"], "Персонаж ушёл дальше правой полосы"
        assert first_pos["x"] > start_pos["x"], "Персонаж не сместился вправо при первом движении"

    def test_player_returns_to_center_after_left_and_right_moves(self, before_and_after_test):
        """Проверяет, что персонаж возвращается в центр после движений влево и вправо"""
        time.sleep(5)  # Ждем старта игры
        start_pos = self.game_play_page.get_player_coordinates()

        self.game_play_page.move_left()
        time.sleep(0.5)
        self.game_play_page.move_right()
        time.sleep(0.5)
        back_pos1 = self.game_play_page.get_player_coordinates()

        assert abs(back_pos1["x"] - start_pos["x"]) < 0.01, "После смещения влево и вправо персонаж не вернулся в центр"

        self.game_play_page.move_right()
        time.sleep(0.5)
        self.game_play_page.move_left()
        time.sleep(0.5)
        back_pos2 = self.game_play_page.get_player_coordinates()

        assert abs(back_pos2["x"] - start_pos["x"]) < 0.01, "После смещения вправо и влево персонаж не вернулся в центр"

    def test_player_jump_and_return_to_ground(self, before_and_after_test):
        """Проверяет, что персонаж может прыгать и возвращается на землю"""
        time.sleep(5)  # Ждем старта игры
        start_pos = self.game_play_page.get_player_coordinates()
        self.game_play_page.jump()
        time.sleep(0.4)  # Ждем анимацию прыжка
        mid_pos = self.game_play_page.get_player_coordinates()
        assert mid_pos["y"] > start_pos["y"], "Персонаж не подпрыгнул"

        assert mid_pos["y"] <= 1.2, f"Слишком высокий прыжок: {mid_pos['y']}"

        time.sleep(1.0)  # Ждем анимацию прыжка
        end_pos = self.game_play_page.get_player_coordinates()
        assert abs(end_pos["y"] - start_pos["y"]) < 0.05, "После прыжка персонаж не вернулся на землю"

    def test_double_jump_not_possible(self, before_and_after_test):
        """Проверяет, что двойной прыжок невозможен"""
        time.sleep(5)  # Ждем старта игры
        self.game_play_page.jump()
        time.sleep(0.4)  # Ждем анимацию прыжка

        self.game_play_page.jump()
        time.sleep(0.4)  # Ждем анимацию прыжка
        second_jump_pos = self.game_play_page.get_player_coordinates()

        assert second_jump_pos["y"] <= 1.2, f"Двойной прыжок не должен работать"
