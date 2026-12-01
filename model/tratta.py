from dataclasses import dataclass
from datetime import time, timedelta

from model.stazione import Stazione


@dataclass
class Tratta:
    id : int
    id_stazione1 : Stazione
    id_stazione2 : Stazione
    distanza : float
    tipo : str
    durata : timedelta
    anno : int

    def __str__(self):
        return f"{self.id} {self.id_stazione1} {self.id_stazione2} {self.distanza} {self.tipo} {self.durata} {self.anno}"

    def __hash__(self):
        return hash(self.id)