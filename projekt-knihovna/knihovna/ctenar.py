"""Čtenář knihovny – ukázka zapouzdření a @property."""


class Ctenar:
    MAX_VYPUJCEK = 3  # třídní atribut – sdílený všemi čtenáři

    def __init__(self, cislo_prukazu: str, jmeno: str, email: str):
        self.cislo_prukazu = cislo_prukazu
        self.jmeno = jmeno
        self.email = email  # volá setter níže → hodnota se zkontroluje

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, hodnota: str) -> None:
        if "@" not in hodnota:
            raise ValueError(f"Neplatný e-mail: {hodnota!r}")
        self._email = hodnota

    def to_dict(self) -> dict:
        return {
            "cislo_prukazu": self.cislo_prukazu,
            "jmeno": self.jmeno,
            "email": self.email,
        }

    def __str__(self) -> str:
        return f"{self.jmeno} (průkaz {self.cislo_prukazu})"

    def __repr__(self) -> str:
        return f"Ctenar({self.cislo_prukazu!r}, {self.jmeno!r}, {self.email!r})"
