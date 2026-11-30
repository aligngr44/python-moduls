from abc import ABC, abstractmethod
from ex0.creature import Creature
from ex1.capability import HealCapability, TransformCapability

class InvalidStrategyError(Exception):
    pass

class BattleStrategy(ABC):
    @abstractmethod
    def is_valid(self, cr_type: Creature) -> bool:
        pass

    @abstractmethod
    def act(self, cr_type: Creature) -> None:
        pass


class NormalStrategy(BattleStrategy):
    def is_valid(self, cr_type: Creature) -> bool:
        return isinstance(cr_type, Creature)
    
    def act(self, cr_type: Creature) -> None:
        if not self.is_valid(cr_type):
            raise InvalidStrategyError(
                f"Invalid Creature '{cr_type.name}' for this normal strategy"
            )
        print(cr_type.attack())


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, cr_type: Creature) -> bool:
        return isinstance(cr_type, TransformCapability)

    def act(self, cr_type: Creature) -> None:
        if not self.is_valid(cr_type):
            raise InvalidStrategyError(
                f"Invalid Creature '{cr_type.name}' for this aggressive strategy"
            )
        print(cr_type.transform())
        print(cr_type.attack())
        print(cr_type.revert())


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, cr_type: Creature) -> bool:
        return isinstance(cr_type, HealCapability)
    
    def act(self, cr_type: Creature) -> None:
        if not self.is_valid(cr_type):
            raise InvalidStrategyError(
                f"Invalid Creature '{cr_type.name}' for this defensive strategy"
            )
        print(cr_type.attack())
        print(cr_type.heal())