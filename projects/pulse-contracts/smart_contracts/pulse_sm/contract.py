from algopy import ARC4Contract, String
from algopy.arc4 import abimethod


class PulseSm(ARC4Contract):
    @abimethod()
    def hello(self, name: String) -> String:
        return "Hello, " + name
