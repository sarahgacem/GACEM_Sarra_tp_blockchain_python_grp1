# blockchain.py
import hashlib
import time
from typing import List


class Block:
    """
    Représente un bloc de la blockchain.z
    """

    def __init__(self, index: int, timestamp: float, data: str, previous_hash: str, nonce: int = 0):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.compute_hash()

    def compute_hash(self) -> str:
        """
        Calcule le hash SHA-256 du bloc en concaténant :
        index + timestamp + data + previous_hash + nonce
        """
        block_string = f"{self.index}{self.timestamp}{self.data}{self.previous_hash}{self.nonce}"
        return hashlib.sha256(block_string.encode("utf-8")).hexdigest()

    def __str__(self) -> str:
        readable_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(self.timestamp))
        return (
            f"--- Bloc {self.index} ---\n"
            f"Horodatage   : {readable_time}\n"
            f"Données      : {self.data}\n"
            f"Hash préc.   : {self.previous_hash}\n"
            f"Nonce        : {self.nonce}\n"
            f"Hash         : {self.hash}\n"
        )


class Blockchain:
    """
    Blockchain minimale avec :
    - création du bloc génésis
    - ajout de blocs
    - preuve de travail (Proof-of-Work)
    - validation de la chaîne
    """

    def __init__(self, difficulty: int = 3):
        self.difficulty = difficulty
        self.chain: List[Block] = []
        self.create_genesis_block()

    def create_genesis_block(self):
        """
        Crée le bloc génésis.
        """
        genesis = Block(0, time.time(), "Bloc Génésis", "0")
        genesis = self.mine_block(genesis)
        self.chain.append(genesis)

    @property
    def last_block(self) -> Block:
        return self.chain[-1]

    def mine_block(self, block: Block) -> Block:
        """
        Preuve de travail :
        le hash doit commencer par un nombre de zéros défini par `difficulty`.
        """
        prefix = "0" * self.difficulty

        while True:
            block.hash = block.compute_hash()
            if block.hash.startswith(prefix):
                return block
            block.nonce += 1

    def add_block(self, data: str) -> Block:
        """
        Ajoute un bloc après application de la preuve de travail.
        """
        new_block = Block(
            index=self.last_block.index + 1,
            timestamp=time.time(),
            data=data,
            previous_hash=self.last_block.hash
        )
        mined = self.mine_block(new_block)
        self.chain.append(mined)
        return mined

    def is_chain_valid(self) -> bool:
        """
        Vérifie l’intégrité totale de la chaîne.
        """
        prefix = "0" * self.difficulty

        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.hash != current.compute_hash():
                return False

            if current.previous_hash != previous.hash:
                return False

            if not current.hash.startswith(prefix):
                return False

        return True
