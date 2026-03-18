class die:
    def __init__(self, top, bottom, front, back, left, right):
        self.top = top
        self.bottom = bottom
        self.front = front
        self.back = back
        self.left = left
        self.right = right
        self.sides = [top, bottom, front, back, left, right]

        self.rot_x = 0
        self.rot_y = 0
        self.rot_z = 0

        self.key = self.create_key()

    def rotate_x(self, rot):
        rot = (8 + rot) % 4

        for r in range(rot):
            self.front, self.top, self.bottom, self.back = self.bottom, self.front, self.back, self.top
            self.rot_x = (self.rot_x + 1) % 4

        # print(self, end=' -> ')

    def rotate_y(self, rot):

        rot = (8 + rot) % 4

        for r in range(rot):
            self.front, self.left, self.back, self.right = self.left, self.back, self.right, self.front
            self.rot_y = (self.rot_y + 1) % 4
        # print(self, end=' -> ')

    def rotate_z(self, rot):
        rot = (8 + rot) % 4
        for r in range(rot):
            self.left, self.right, self.top, self.bottom = self.top, self.bottom, self.right, self.left

            self.rot_z = (self.rot_z + 1) % 4
        # print(self, end=' -> ')

    def __str__(self):
        return f'{self.top}{self.bottom}{self.front}{self.back}{self.left}{self.right}'

    def __repr__(self):
        return f'{self.top}{self.bottom}{self.front}{self.back}{self.left}{self.right}'

    def create_key(self):
        lowest_order = int(10**10)
        for i in range(4):
            self.rotate_x(1)
            for j in range(4):
                self.rotate_y(1)
                for k in range(4):
                    self.rotate_z(1)
                    order_number = int(str(self))
                    # print(f'order number: {order_number}, ({i}, {j})')
                    if order_number <= lowest_order:
                        lowest_order = order_number

        # print(f'lowest_order: {lowest_order}')
        return str(lowest_order)


n = int(input().strip())

# inp = """6 5 6 5 2 6"""

# inp_v = inp.splitlines()

# n = len(inp_v)
dice_count_map = {}

for i in range(n):
    # ds = inp_v[i]
    # print(*list(map(str, ds.strip().split())))
    sides = list(map(str, input().strip().split()))
    # sides = list(map(str, ds.strip().split()))
    # print(i, sides)
    d = die(*sides)

    if d.key not in dice_count_map:
        dice_count_map[d.key] = 0

    dice_count_map[d.key] += 1
print(max(dice_count_map.values()))
