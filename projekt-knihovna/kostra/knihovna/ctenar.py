"""Čtenář knihovny – ukázka zapouzdření a @property."""


class Ctenar:
    MAX_VYPUJCEK = 3  # třídní atribut – sdílený všemi čtenáři

    def __init__(self, cislo_prukazu: str, jmeno: str, email: str):
        # TODO: doplnit na přednášce
        raise NotImplementedError

    @property
    def email(self) -> str:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    @email.setter
    def email(self, hodnota: str) -> None:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def to_dict(self) -> dict:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def __str__(self) -> str:
        # TODO: doplnit na přednášce
        raise NotImplementedError

    def __repr__(self) -> str:
        # TODO: doplnit na přednášce
        raise NotImplementedError
