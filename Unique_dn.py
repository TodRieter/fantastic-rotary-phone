

# TODO: use division and modulus to construct regular dice. Something like len(values)//shape

class Dice:

    def __init__(self, values, shape_sides, schlafli):

        # alpha_d is an angle used to identify the shape of the face.

        # use the larger schlafli number for the cycle_size (not 100% if this is correct)
        self.cycle_size = max(schlafli)

        # the number of cycles * size of each cycle is equal to the number of faces
        self.cycle_count = len(values)//self.cycle_size

        self.x_rot = 0  # track how many rotations on the x-axis have taken place

        self.die_sides = values

    def rotate_x(self, r=1):
        self.x_rot += 1  # increase the rotation counter
        self.x_rot %= self.cycle_size  # return to 0 if the cycle is complete

        # if the die has 6 or less sides this is the only change
        if len(self.die_sides) <= 6:
            # this kind of swap happens when the values cross from one side of the die to the next (on a d6 this happens every rotation)
            self.die_sides[2], self.die_sides[3], self.die_sides[4], self.die_sides[
                5] = self.die_sides[4], self.die_sides[5], self.die_sides[3], self.die_sides[2]
            return

        # TODO: do this for each individual cycle on the die and turn A, B, C, D -> C, D, B, A at the half way point of each cycle
        for i in range(2, len(self.die_sides)-2, 2):
            # TODO: check if the numbers are changing sides on the die (should be if the numbers below the halfway point are moving to above the halfway point)
            # print(self)
            # print()
            if self.should_swap(i + 2, i):
                self.die_sides[i], self.die_sides[i+1], self.die_sides[i + 2], self.die_sides[
                    i + 3] = self.die_sides[i + 2], self.die_sides[i + 3], self.die_sides[i + 1], self.die_sides[i]

            else:    # if the numbers aren't changing sides then shift both over by 2
                self.die_sides[i], self.die_sides[i +
                                                  1], self.die_sides[i+2], self.die_sides[i+3] = self.die_sides[i+2], self.die_sides[i+3], self.die_sides[i], self.die_sides[i+1]

    def rotate_y(self, r=1):
        pass

    def should_swap(self, new_index, old_index):
        should_swap_v = new_index % self.cycle_size//2 == 1 and old_index < new_index
        return should_swap_v

    def __str__(self):

        return f'd{len(self.die_sides)}: {self.die_sides}\n\tcycle_size: {self.cycle_size}, cylce_count: {self.cycle_count}'


side_count = 6
shape_sides = 4
shlafli = (4, 3)

sides = [i+1 if (i+2) % 2 == 0 else 1+side_count -

         i for i in range(side_count)]


print(f'sides: {sides}')

d6 = Dice(sides, shape_sides, shlafli)


side_count = 12
shape_sides = 5
schlafli = {5, 3}

sides = [1, 12, 2, 11, 3, 10, 5, 8, 6, 7, 4, 9]


d12 = Dice(sides, shape_sides, shlafli)

d20 = Dice([20, 1, 2, 19, 18, 3, 4, 17, 14, 7, 6,
           15, 16, 5, 8, 13, 10, 11, 12, 9], 3, (3, 5))


for _ in range(d12.cycle_size + 2):

    print(f'\nx: + {d12.x_rot}')
    print(str(d12.die_sides))
    d12.rotate_x()
    print()
