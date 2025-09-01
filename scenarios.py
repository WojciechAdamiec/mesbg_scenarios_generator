from dataclasses import dataclass


@dataclass
class Scenario:
    name: str
    pool_number: int


@dataclass
class Pool:
    name: str
    number: int
    scenarios: list[Scenario]


@dataclass
class Scenarios:
    pools: list[Pool]

    def get_pool(self, number: int) -> Pool:
        for pool in self.pools:
            if pool.number == number:
                return pool
        raise ValueError(f"Pool with number {number} not found")
    
    def get_all_scenarios(self) -> list[Scenario]:
        all_scenarios = []
        for pool in self.pools:
            all_scenarios.extend(pool.scenarios)
        return all_scenarios



default_scenarios = Scenarios(pools=
    [
        Pool(
            name="Hold Objective",
            number=1,
            scenarios=[
                Scenario(name="Domination", pool_number=1),
                Scenario(name="Capture and Control", pool_number=1),
                Scenario(name="Breakthrough", pool_number=1),
                Scenario(name="Stake a Claim", pool_number=1),
            ]
        ),
        Pool(
            name="Kill The Enemy",
            number=2,
            scenarios=[
                Scenario(name="To the Death!", pool_number=2),
                Scenario(name="Lords of Battle", pool_number=2),
                Scenario(name="Assassination", pool_number=2),
                Scenario(name="Contest of Champions", pool_number=2),
            ]
        ),
        Pool(
            name="Maelstrom of Battle",
            number=3,
            scenarios=[
                Scenario(name="Hold Ground", pool_number=3),
                Scenario(name="Heirloom of Ages Past", pool_number=3),
                Scenario(name="Sites of Power", pool_number=3),
                Scenario(name="Command the Battlefield", pool_number=3),
            ]
        ),
        Pool(
            name="Object",
            number=4,
            scenarios=[
                Scenario(name="Destroy the Supplies", pool_number=4),
                Scenario(name="Retrieval", pool_number=4),
                Scenario(name="Seize the Prizes", pool_number=4),
                Scenario(name="Treasure Hoard", pool_number=4),
            ]
        ),
        Pool(
            name="Manoeuvring",
            number=5,
            scenarios=[
                Scenario(name="Reconnoitre", pool_number=5),
                Scenario(name="Storm the Camp", pool_number=5),
                Scenario(name="Divide and Conquer", pool_number=5),
                Scenario(name="Escort the Wounded", pool_number=5),
            ]
        ),
        Pool(
            name="Unique",
            number=6,
            scenarios=[
                Scenario(name="Fog of War", pool_number=6),
                Scenario(name="Clash by Moonlight", pool_number=6),
                Scenario(name="Lead from the Front", pool_number=6),
                Scenario(name="Convergence", pool_number=6),
            ]
        ),
    ]
)