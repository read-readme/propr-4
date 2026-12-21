from enum import Enum, auto
from copy import deepcopy


class Transport(Enum):
    BUS = auto()
    PLANE = auto()
    TRAIN = auto()
    CAR = auto()


class Hotel(Enum):
    THREE_STARS = auto()
    FOUR_STARS = auto()
    FIVE_STARS = auto()


class Food(Enum):
    NONE = auto()
    BREAKFAST = auto()
    ALL_INCLUSIVE = auto()


class Guide(Enum):
    NONE = auto()
    POLISH = auto()
    ENGLISH = auto()
    GERMAN = auto()


class Attraction(Enum):
    MUSEUM = auto()
    AQUAPARK = auto()
    NATIONAL_PARK = auto()



class Trip:
    def __init__(self):
        self.transport = None
        self.hotel = None
        self.guide = None
        self.food = None
        self.attractions = []

    def clone(self):
        return deepcopy(self)

    def show(self):
        print("TRIP")
        print(f"{self.transport=}, {self.hotel=}, {self.guide=}, {self.food=}, {self.attractions=}")


class TripBuilder:
    def __init__(self):
        self.trip = Trip()

    def set_transport(self, transport):
        self.trip.transport = transport
        return self

    def set_hotel(self, hotel):
        self.trip.hotel = hotel
        return self

    def set_guide(self, guide):
        self.trip.guide = guide
        return self

    def set_food(self, food):
        self.trip.food = food
        return self

    def add_attraction(self, attraction):
        self.trip.attra ctions.append(attraction)
        return self

    def build(self):
        result = self.trip
        self.trip = Trip()
        return result
    
trip = TripBuilder().set_transport(Transport.PLANE).set_hotel(Hotel.FIVE_STARS).set_guide(Guide.ENGLISH).set_food(Food.ALL_INCLUSIVE).add_attraction(Attraction.MUSEUM).add_attraction(Attraction.AQUAPARK).build()
