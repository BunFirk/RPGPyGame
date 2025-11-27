from rich import box
from rich.console import Console
from rich.align import Align
from rich.prompt import Prompt
from rich.text import Text
from rich.panel import Panel
from rich.layout import Layout
import readchar
import random

from modules.classes import local_player_class
from modules.classes.enemy_class import Enemy

console = Console()

main_layout = Layout(name="main_layout")
battle_log_text = ""


def update_log(new_message: str, color: str = "white"):
    global battle_log_text

    new_line_markup = f"[dim]>[/dim] [{color}]{new_message}[/{color}]\n"

    battle_log_text = new_line_markup + battle_log_text

    log_lines = battle_log_text.split('\n')
    log_lines = [line for line in log_lines if line.strip()][:10]

    battle_log_text = '\n'.join(log_lines)


def create_layout(enemy: Enemy):
    player_content = Align.center(
        Text.from_markup(local_player_class.player_global.get_player(), justify="left"),
        vertical="top",
        height=10
    )

    enemy_content = Align.center(
        Text.from_markup(enemy.get_enemy(), justify="left"),
        vertical="top",
        height=10
    )

    main_layout.split_column(
        Layout(name="stats_row", size=15),
        Layout(name="log_row", ratio=1)
    )

    main_layout["stats_row"].split_row(
        Layout(name="enemy", size=45),
        Layout(name="player", size=45)
    )

    main_layout["enemy"].update(Panel(enemy_content, title="[red]Противник[/red]", box=box.ROUNDED))
    main_layout["player"].update(Panel(player_content, title="[blue]Ваш персонаж[/blue]", box=box.ROUNDED))

    log_display_text = Text.from_markup(battle_log_text)
    main_layout["log_row"].update(
        Panel(Align.center(log_display_text, vertical="top"), title="[yellow]Лог боя[/yellow]", box=box.ROUNDED))


def main(text_bold: bool = True, text_color: str = "white", background_color: str = "black"):
    with console.screen(style=f'{"bold" if text_bold else ""} {text_color} on {background_color}') as screen:
        text_content = Align.center(
            Text.from_markup(f"""
{local_player_class.player_global.get_player()}

:crossed_swords:  | [italic]Чтобы вступить в бой введите[/italic] [red]1[/red]
            """, justify="center"),
            vertical="middle",
        )
        screen.update(Panel(text_content, box=box.ROUNDED))

        broooLetsFight = Prompt.ask("[yellow]> [/yellow]", choices=['1'])

        if broooLetsFight != '1':
            return

    enemy = Enemy()
    enemy.generate_enemy()
    enemy.max_hp = enemy.hp

    global battle_log_text
    battle_log_text = ""

    while enemy.hp > 0 and local_player_class.player_global.hp > 0:

        console.clear()
        create_layout(enemy)
        console.print(main_layout)

        action = Prompt.ask(
            "[yellow]Действие[/yellow]: [1] Ударить | [2] Сбежать [yellow]>[/yellow]",
            choices=['1', '2']
        )

        if action == '1':

            player_damage_base = 3 + local_player_class.player_global.agility // 5
            player_damage = random.randint(player_damage_base, player_damage_base + 4)

            enemy_damage = random.randint(3, 8)

            enemy.hp -= player_damage

            update_log(f"Вы нанесли {enemy.name} -> {player_damage} урона.", "green")

            if enemy.hp > 0:
                local_player_class.player_global.hp -= enemy_damage
                update_log(f"{enemy.name} нанес вам ответный удар -> {enemy_damage} урона.", "red")

        elif action == '2':

            if random.randint(1, 8) == 1:
                update_log("Вам удалось сбежать с поля боя!", "green")
                break
            else:
                enemy_damage = random.randint(3, 8)
                local_player_class.player_global.hp -= enemy_damage
                update_log("Попытка побега не удалась. Вы теряете ход!", "red")
                update_log(f"{enemy.name} нанес вам ответный удар -> {enemy_damage} урона.", "red")

        console.clear()
        create_layout(enemy)
        console.print(main_layout)

        readchar.readkey()

    console.clear()

    if local_player_class.player_global.hp <= 0:

        console.print(Panel(
            Align.center(Text.from_markup("[bold red]ВЫ ПРОИГРАЛИ![/bold red]\nВаше здоровье упало до нуля."),
                         vertical="middle"),
            title="[red]КОНЕЦ ИГРЫ[/red]",
            box=box.DOUBLE
        ))
        readchar.readkey()
        exit()

    elif enemy.hp <= 0:

        local_player_class.player_global.ex += enemy.ex
        console.print(Panel(
            Align.center(Text.from_markup(
                f"[bold green]ПОБЕДА![/bold green]\nВы победили {enemy.name} и получили [violet]{enemy.ex}[/violet] опыта."),
                         vertical="middle"),
            title="[green]БОЙ ОКОНЧЕН[/green]",
            box=box.DOUBLE
        ))
        readchar.readkey()
        main()

    else:

        console.print(Panel(
            Align.center(Text.from_markup("[bold yellow]Вы сбежали![/bold yellow]\nПоищите другого противника."),
                         vertical="middle"),
            title="[yellow]ПОБЕГ[/yellow]",
            box=box.DOUBLE
        ))
        readchar.readkey()
        main()


if __name__ == "__main__":
    main()