from typing import Annotated
from config import DRAW_SIZE, NUMBER_OF_GAMES, UNIQUE_POOLS, UNIQUE_SCENARIOS
from scenarios import default_scenarios
from rich import print
from rich.console import Console
from rich.table import Table
from random import choice
import typer


app = typer.Typer()


def get_scenarios(debug: bool = False) -> None:
    already_used_scenarios = list()

    for game_idx in range(NUMBER_OF_GAMES):
        all_scenarios = default_scenarios.get_all_scenarios()
        currently_drawn_scenarios = list()
        currently_drawn_pools = list()

        while len(currently_drawn_scenarios) != DRAW_SIZE:
            scenario = choice(all_scenarios)

            if UNIQUE_SCENARIOS and scenario in already_used_scenarios:
                continue

            if UNIQUE_POOLS and scenario.pool_number in currently_drawn_pools:
                continue

            if scenario not in currently_drawn_scenarios:
                currently_drawn_scenarios.append(scenario)
                currently_drawn_pools.append(scenario.pool_number)
                already_used_scenarios.append(scenario)
        
        print()
        print(f"Game {game_idx + 1}:")
        for scenario in currently_drawn_scenarios:
            pool = default_scenarios.get_pool(scenario.pool_number)
            print(f"- [red]{scenario.name}[/red] (Pool: [cyan]{pool.name}[/cyan])")
    
    print()

    if debug:
        print_debug_info(already_used_scenarios)


def print_debug_info(already_used_scenarios):
    table = Table(title=f"[{len(already_used_scenarios)}] Scenarios Debug Info")

    for pool in default_scenarios.pools:
        table.add_column(f"Pool {pool.number}: {pool.name}", style="bold")
        
    for i in range(max(len(pool.scenarios) for pool in default_scenarios.pools)):
        row = []
        for pool in default_scenarios.pools:
            if i < len(pool.scenarios):
                scenario = pool.scenarios[i]
                if scenario in already_used_scenarios:
                    row.append(f"[red]{scenario.name}[/red]")
                else:
                    row.append(scenario.name)
            else:
                row.append("")
        table.add_row(*row)

    console = Console()
    console.print(table)
    print()


@app.command(help="Draw scenarios for the games.")
def main(debug: Annotated[bool, typer.Option("--debug", "-d", help="Enables debug stats")] = False):
    get_scenarios(debug=debug)


if __name__ == "__main__":
    app()
