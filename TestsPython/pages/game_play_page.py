from alttester import By, AltObject

from base.base_object import BaseObject
from enums.assembly import AssemblyName
from enums.component_name import ComponentName


class GamePlayPage(BaseObject):

    def __init__(self, altdriver):
        BaseObject.__init__(self, altdriver)

    @property
    def pause_button(self) -> AltObject:
        return self.altdriver.wait_for_object(By.NAME, 'pauseButton', timeout=2)

    @property
    def character(self) -> AltObject:
        return self.altdriver.wait_for_object(By.NAME, 'PlayerPivot', timeout=2)

    @property
    def obstacles(self) -> list[AltObject]:
        return self.altdriver.find_objects_which_contain(By.NAME, 'Obstacle')

    def is_displayed(self) -> bool:
        return self.pause_button and self.character

    def press_pause(self) -> None:
        self.pause_button.tap()

    def get_current_life(self) -> int:
        return int(self.character.get_component_property(
            ComponentName.CHARACTER_INPUT_CONTROLLER.value, 
            'currentLife', 
            AssemblyName.CSHARP.value
        ))

    def jump(self) -> None:
        self.character.call_component_method(
            ComponentName.CHARACTER_INPUT_CONTROLLER.value, 
            'Jump', 
            AssemblyName.CSHARP.value
        )

    def slide(self) -> None:
        self.character.call_component_method(
            ComponentName.CHARACTER_INPUT_CONTROLLER.value, 
            'Slide', 
            AssemblyName.CSHARP.value
        )

    def move_right(self) -> None:
        self.character.call_component_method(
            ComponentName.CHARACTER_INPUT_CONTROLLER.value, 
            'ChangeLane', 
            AssemblyName.CSHARP.value, 
            parameters=['1']
        )

    def move_left(self) -> None:
        self.character.call_component_method(
            ComponentName.CHARACTER_INPUT_CONTROLLER.value, 
            'ChangeLane', 
            AssemblyName.CSHARP.value, 
            parameters=['-1']
        )

    def avoid_obstacles(self, number_of_obstacles: int = 10, invincible: bool = False) -> None:
        character = self.character

        if invincible:
            character.call_component_method(
                ComponentName.CHARACTER_INPUT_CONTROLLER.value, 
                'CheatInvincible', 
                AssemblyName.CSHARP.value, 
                parameters=['true']
            )

        moved_left = False
        moved_right = False

        for _ in range(number_of_obstacles):
            obstacles = [obstacle for obstacle in self.obstacles if character.worldZ < obstacle.worldZ]
            obstacles = sorted(
                [o for o in self.obstacles if o.worldZ > character.worldZ],
                key=lambda o: o.worldZ
            )

            if not obstacles:
                continue

            obstacle = obstacles[0]
            next_obstacle = obstacles[1] if len(obstacles) > 1 else obstacle

            print('OBSTACLE: {}, z: {}, x: {}'.format(obstacle.name, obstacle.worldZ, obstacle.worldX))
            print('NEXT: {}, z: {}, x: {}'.format(next_obstacle.name, next_obstacle.worldZ, next_obstacle.worldX))

            while obstacle.worldZ - character.worldZ > 5:
                character = self.character
                obstacle = self.altdriver.find_object(By.ID, obstacle.id)

            if 'Barrier' in obstacle.name or 'Rat' in obstacle.name:
                self.jump()
            else:
                if obstacle.worldZ == next_obstacle.worldZ:
                    if obstacle.worldX == character.worldX:
                        if next_obstacle.worldX == -1.5:
                            self.move_right()
                            moved_right = True
                        else:
                            self.move_left()
                            moved_left = True
                    elif next_obstacle.worldX == character.worldX:
                        if obstacle.worldX == -1.5:
                            self.move_right()
                            moved_right = True
                        else:
                            self.move_left()
                            moved_left = True
                elif obstacle.worldX == character.worldX:
                    self.move_right()
                    moved_right = True

            while character.worldZ < obstacle.worldZ and character.worldX < 99:
                obstacle = self.altdriver.find_object(By.ID, obstacle.id)
                character = self.character

            # move back to the center lane
            if moved_left:
                self.move_right()
                moved_left = False

            if moved_right:
                self.move_left()
                moved_right = False

    @property
    def game_state(self) -> AltObject:
        return self.altdriver.find_object(By.COMPONENT, ComponentName.GAME_STATE.value)

    def open_game_over_popup(self) -> None:
        self.game_state.call_component_method(
            ComponentName.GAME_STATE.value,
            "OpenGameOverPopup",
            AssemblyName.CSHARP.value
        )

    def force_game_over(self) -> None:
        self.game_state.call_component_method(
            ComponentName.GAME_STATE.value,
            "GameOver",
            AssemblyName.CSHARP.value
        )

    def get_player_coordinates(self) -> dict:
        player = self.altdriver.find_object(By.NAME, "CharacterSlot")
        return player.get_component_property(
            ComponentName.TRANSFORM.value, 
            "localPosition", 
            AssemblyName.CORE.value
        )
