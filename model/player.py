from attrs import define
from typing import ClassVar
from model.rigidbody import RigidBody
import model.protocols as proto

@define
class Player(proto.Player):
    HEAL_AMOUNT: ClassVar[int] = 50
    _rigid_body: RigidBody
    _weapon: proto.Weapon | None = None
    _armor: proto.Armor | None = None
    _health: int = 100
    _max_health: int = 100
    _money: int = 20
    _medkits: int = 1

    def move(self, dt: float) -> None:
        self._rigid_body.update(dt)

    def use_weapon(self) -> None:
        if self._weapon is not None:
            self._weapon.use()

    def heal(self) -> None:
        if self._medkits <= 0:
            return
        self._medkits -= 1
        self._health = min(self._max_health, self._health + self.HEAL_AMOUNT)

    def take_damage(self, damage) -> None:
        self._health = max(0, self._health - damage)

    def wear_armor(self) -> None:
        ...

    @property
    def rigid_body(self) -> RigidBody:
        return self._rigid_body

    @property
    def health(self) -> int:
        return self._health

    @property
    def max_health(self) -> int:
        return self._max_health

    @property
    def money(self) -> int:
        return self._money

    @property
    def medkits(self) -> int:
        return self._medkits

    @property
    def weapon(self) -> proto.Weapon | None:
        return self._weapon

    @property
    def armor(self) -> proto.Armor | None:
        return self._armor