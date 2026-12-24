from attrs import define
import model.protocols as proto

@define
class Weapon(proto.Weapon):
    _damage: int
    _weight: int
    _cost: int
    _possible_usings: int

    def use(self) -> None:
        if self._possible_usings <= 0:
            return
        self._possible_usings -= 1

    @property
    def damage(self) -> int:
        return self._damage

    @property
    def weight(self) -> int:
        return self._weight

    @property
    def cost(self) -> int:
        return self._cost

    @property
    def possible_usings(self) -> int:
        return self._possible_usings