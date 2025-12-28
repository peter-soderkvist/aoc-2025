import copy
import logging


class Day1:
    min: int = 0
    max: int = 99
    dial: int = 50
    counter: int = 0
    
    def __init__(self, log_level=logging.INFO):
        self.logger = logging.getLogger(__name__)
        self.logger.setLevel(log_level)

    def part1(self, input_data):
        # Implement the logic for part 1 here
        for line in input_data.splitlines():
            self.logger.debug(f"{line=}")
            direction = line[0]
            steps = int(line[1:])
            
            self.turn_dial(direction, steps)
            self.logger.debug(f"The dial is rotated {direction}{steps}, to point at {self.dial}.")
            if self.dial_at_min():
                self.logger.debug(f"Dial at {self.min}, incrementing counter")
                self.counter += 1
        
        self.logger.info(f"Counter: {self.counter}\n")


    def part2(self, input_data):
        self.logger.debug(f"{self.dial=}, {self.counter=}")
        # Implement the logic for part 2 here
        for line in input_data.splitlines():
            #print(f"{line=}")
            direction = line[0]
            steps = int(line[1:])

            if steps > self.max:
                rotations = steps // (self.max + 1)
                steps = int(str(steps)[1:])  # remove full rotations from steps
                self.logger.debug(f"Dial rotated {rotations} full rotations")
                self.counter += rotations
            
            current_dial = copy.deepcopy(self.dial)
            
            self.turn_dial(direction, steps)
            self.logger.debug(f"The dial is rotated {direction}{steps}, to point at {self.dial}.")

            if self.dial_at_min():
                self.logger.debug(f"Dial at {self.min}, incrementing counter")
                self.counter += 1
            else:
                if self.dial_passing_min(current_dial, direction, steps):
                    self.logger.debug(f"Dial passing {self.min}, incrementing counter")
                    self.counter += 1
        
        self.logger.info(f"Counter: {self.counter}\n")

    def turn_dial(self, direction: str, steps: int):
        if direction == 'L':
            self.dial = (self.dial - steps) % (self.max + 1)
        if direction == 'R':
            self.dial = (self.dial + steps) % (self.max + 1)

    def dial_at_min(self):
        return self.dial == self.min
    
    def dial_passing_min(self, dial: int, direction: str,steps: int):
        if direction == 'L':
            return True if (dial - steps) < self.min and dial != self.min else False
        if direction == 'R':
            return True if (dial + steps) > self.max and dial != self.min else False