import digitalio as dio

# a switch takes a list of tuples
# format is (directx input number (-1), board gpio, and optionally a dx input number for an off position)
class Switch:
    DX_BUTTON = 0
    DIGITAL_INPUT = 1

    def __init__(self, position_map, off_button=None):
        self.positions = []
        self.last_state = []
        self.off_button = off_button

        for position in position_map:
            pos = dio.DigitalInOut(position[Switch.DIGITAL_INPUT])
            pos.direction = dio.Direction.INPUT
            pos.pull = dio.Pull.UP
            self.positions.append((position[Switch.DX_BUTTON], pos))
            self.last_state.append(not pos.value)

    def scan(self, force_update=False):
        state = []
        for i in range(len(self.positions)):

            value = not self.positions[i][Switch.DIGITAL_INPUT].value
            if value != self.last_state[i] or force_update == True:
                state.append((self.positions[i][Switch.DX_BUTTON], value))
                self.last_state[i] = value
        # only check the off position if its defined and there is a change
        # state will be empty if there are no changes
        if self.off_button and state:
            # if any of the last state positions are true the off must be false
            state.append((self.off_button, not any(self.last_state)))
        return state
