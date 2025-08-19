import os
import sys

from alttester import AltDriver

sys.path.append(os.path.dirname(__file__))


class BaseObject:

    def __init__(self, altdriver):
        self.altdriver: AltDriver = altdriver
