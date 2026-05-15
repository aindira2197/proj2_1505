class Room:
    def __init__(self, number):
        self.number = number
        self.busy = False

    def book(self):
        if not self.busy:
            self.busy = True
            print("Xona band qilindi")
        else:
            print("Xona band")

    def free_room(self):
        self.busy = False
        print("Xona boshatildi")

rooms = {}

rooms[101] = Room(101)
rooms[102] = Room(102)
rooms[103] = Room(103)

for number, room in rooms.items():
    print(number, room.busy)

rooms[101].book()
rooms[101].book()
rooms[101].free_room()

for number, room in rooms.items():
    print(number, room.busy)
