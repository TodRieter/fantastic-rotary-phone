

# TODO: use division and modulus to construct regular dice. Something like len(values)//shape

class Dice:

    def __init__(self, values, schlafli):

        # alpha_d is an angle used to identify the shape of the face.

        # use the larger schlafli number for the cycle_size (not 100% if this is correct)
        self.cycle_size = max(schlafli)

        # the number of cycles * size of each cycle is equal to the number of faces
        self.cycle_count = len(values)//self.cycle_size

        self.x_rot = 0  # track how many rotations on the x-axis have taken place
        self.y_rot = 0

        self.die_sides = values

    # this only works if the faces that difine the axis don't move. Some dice have symetries where every number moves
    def rotate_y(self, r=1):
        self.y_rot += 1  # increase the rotation counter
        self.y_rot %= self.cycle_size  # return to 0 if the cycle is complete

        # for each individual cycle on the die turn A, B, C, D -> C, D, B, A at the half way point of each cycle
        for i in range(2, len(self.die_sides)-2, 2):
            # print(self)
            # print()

            # check if the number is changing sides
            if self.should_swap(i + 2, i):
                print(f'{i}: doing swap!')
                self.die_sides[i], self.die_sides[i+1], self.die_sides[i + 2], self.die_sides[
                    i + 3] = self.die_sides[i + 2], self.die_sides[i + 3], self.die_sides[i + 1], self.die_sides[i]

            else:    # if the numbers aren't changing sides then shift both over by 2
                self.die_sides[i], self.die_sides[i +
                                                  1], self.die_sides[i+2], self.die_sides[i+3] = self.die_sides[i+2], self.die_sides[i+3], self.die_sides[i], self.die_sides[i+1]

    def rotate_x(self, r=1):
        self.x_rot = (self.y_rot + 1) % self.cycle_size

    def should_swap(self, new_index, old_index):
        # if the new index
        should_swap_v = new_index % self.cycle_size <= self.cycle_size//2
        return should_swap_v

    def __str__(self):

        return f'd{len(self.die_sides)}: {self.die_sides}\n\tcycle_size: {self.cycle_size}, cylce_count: {self.cycle_count}'


side_count = 6
shape_sides = 4
shlafli = (4, 3)

sides = [1, 6, 2, 5, 3, 4]


print(f'sides: {sides}')

d6 = Dice(sides, shlafli)

side_count = 12
schlafli = {5, 3}

sides = [1, 12, 2, 11, 3, 10, 5, 8, 6, 7, 4, 9]

d8 = Dice([1, 6, 8, 3, 5, 2, 4, 7], (3, 5))
d12 = Dice(sides, shlafli)
d20 = Dice([20, 1, 2, 19, 18, 3, 4, 17, 14, 7, 6,
           15, 16, 5, 8, 13, 10, 11, 12, 9], (3, 5))

dice_to_roll = [d6, d8, d12, d20]

for d in dice_to_roll:
    for _ in range(d.cycle_size + 2):

        print(f'\ny: + {d.y_rot}')
        print(str(d.die_sides))
        d.rotate_y()
        print()
