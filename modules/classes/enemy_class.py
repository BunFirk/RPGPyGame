import random

from rich.console import Console

console = Console()

class Enemy:
    def __init__(self):
        self.max_hp = 0
        self.damage = 0
        self.hp = 0
        self.ex = 0
        self.name = "..."


    def generate_enemy(self):
        self.ex = random.randint(3, 10)
        self.hp = random.randint(20, 30)
        self.name = random.choice(['Дворф', 'Слизь', 'Эльф', 'Вампир'])

    def get_enemy(self):
        return f"""
[red]{self.name}[/red]
------------
[green]:heartpulse: | [italic]Здоровье[/italic]: {self.hp}/{self.max_hp}[/green]
:sparkles: | [italic]Опыт (ex)[/italic]: [violet]{self.ex}[/violet]
"""