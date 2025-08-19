import os
import sys
import time

import pytest
from alttester import AltDriver

from pages.game_play_page import GamePlayPage
from pages.get_another_chance_page import GetAnotherChancePage
from pages.main_menu_page import MainMenuPage
from pages.pause_overlay_page import PauseOverlayPage
from popup.confirm_popup import ConfirmPopup
from window.settings_window import SettingsWindow

sys.path.append(os.path.dirname(__file__))


@pytest.fixture(scope="session")
def altdriver():
    altdriver = AltDriver()

    print("altdriver started")

    yield altdriver

    altdriver.stop()


@pytest.fixture(scope="function")
def clear_progress(altdriver):
    """Открыть настройки и сбросить прогресс игрока"""
    main_menu = MainMenuPage(altdriver)
    assert main_menu.is_displayed(), "Главное меню не отображено"

    main_menu.settings_button.tap()
    settings = SettingsWindow(altdriver)
    assert settings.is_displayed(), "Окно Settings не открылось"

    settings.delete_data_button.tap()

    confirm = ConfirmPopup(altdriver)
    assert confirm.is_displayed(), "ConfirmPopup не открылся"
    confirm.yes_button.tap()
    assert confirm.is_closed(), "ConfirmPopup не закрылся"

    settings.close()
