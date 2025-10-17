from datetime import datetime
from dataclasses import dataclass
from typing import Literal
import uuid
from typing import Dict, List


class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self.balance = balance
        self.account_id = uuid.uuid4()
    
    def deposite(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amout must be positive")
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficent funds")
        self.balance -= amount

    
    def transfer_to(self, other, amount: float) -> None:
        fund = self.withdraw(amount)
        other.deposite(fund)


    def __str__(self) -> str:
        return f"BankAccount(owner={self.owner}, balance={self.balance:.2f})"

    def __repr__(self) -> str:
        # repr should be unambigious ; useful in debugging
        return f"BankAccount(owner={self.owner}, balance={self.balance:.2f}"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.owner == other.owner and self.balance == other.balance

    def __hash__(self):
        return hash((self.owner, round(self.balance, 2)))


# acct = BankAccount("Jane", 100.0)

@dataclass()
class Transactions:
    type: Literal["deposit", "widthdraw"]
    amount: float
    timestamp: datetime
    note: str = ""

    def __str__(self) -> str:
        ts = self.timestamp.isoformat(sep=' ', timespec='seconds')
        return f"[{ts}] {self.type.upper():7} {self.amount:8.2f} {self.note}"


# ts = Transactions("deposit", 50.0, datetime.utcnow(), note="Salary")
# print(ts)




class Bank:
    def __init__(self):
        self._accounts: Dict[str, BankAccount] = {}
        self._transactions: Dict[str, List[Transactions]] = {}

    
    def create_account(self, owner: str, initial_deposit: float = 0.0) -> BankAccount:
        if owner in self._accounts:
            raise ValueError(f"Account owner already exisit")

        # account_id = uuid.uuid4()
        acct = BankAccount(owner, initial_deposit)
       
        # acct.account_id = account_id

        self._accounts[owner] = acct
        self._transactions[owner] = []
        if initial_deposit > 0:
            self._transactions[owner].append(Transactions("deposit", initial_deposit, datetime.utcnow(), note="Initial deposit"))
        return acct

    def get_account(self, owner: str) -> BankAccount:
        try:
            return self._accounts[owner]
        except KeyError:
            raise KeyError("Account not found")

    def deposit(self, owner: str, amount: float, note: str = ""):
        acct = self.get_account(owner)
        acct.deposite(amount)
        self._transactions[owner].append(Transactions("deposit", amount, datetime.utcnow(), note=note))

    def withdraw(self, owner: str, amount: float, note: str = ""):
        acct = self.get_account(owner)
        acct.withdraw(amount)
        self._transactions[owner].append(Transactions("widthdraw", amount, datetime.utcnow(), note=note))


    def transfer_to(self, from_owner:str, to_owner:str, amount: float, note: str = "Transfer"):
        """Transfer money between two accounts in the same bank."""

        if from_owner == to_owner:
            raise ValueError("Cannot transger to the same account")
        
        if from_owner not in self._accounts or to_owner not in self._accounts:
            raise KeyError("Both accounts must exist in the same bank")


        from_acct = self._accounts[from_owner]
        to_acct = self._accounts[to_owner]

        # Try to withdraw first (will raise if insufficient funds)
        from_acct.withdraw(amount)
        to_acct.deposite(amount)

        now = datetime.utcnow()
        self._transactions[from_owner].append(Transactions("Withdraw", amount, now, note=f"Transfer to {to_owner}"))
        self._transactions[to_owner].append(Transactions("Withdraw", amount, now, note=f"Transfer to {from_acct}"))

    def transfer_to_external(
        self, 
        from_owner: str, 
        to_owner: str, 
        amount: float,
        other_bank: "Bank",
        note: str = "External Transfer"
    ):
        """Transfer funds from one bank to another safely"""

        if not isinstance(other_bank, Bank):
            raise TypeError("other_bank must be a Bank instance")

        if from_owner not in self._accounts:
            raise KeyError(f"{from_owner} does not exist in source bank")

        if to_owner not in other_bank._accounts:
            raise KeyError(f"{to_owner} does not exist in target banks")

        if amount <= 0:
            raise ValueError("Transfer amount msut be positive")

        # Step 1: withdraw from source
        source_acct = self._accounts[from_owner]
        source_acct.withdraw(amount)

        # Step 2: deposit into target
        target_acct = other_bank._accounts[to_owner]
        target_acct.deposite(amount)

        # Step 3: record transaction in both banks
        now = datetime.utcnow()
        self._transactions[from_owner].append(Transactions("Withdraw", amount, now, note=f"Transger to {target_acct}"))

        other_bank._transactions[to_owner].append(Transactions("deposit", amount, now, note=f"Transfer from {from_owner}"))

        print(f"✅ {from_owner} transferred {amount} from {id(self)} → {to_owner} in {id(other_bank)}")


    def transaction_history(self, owner: str) -> List[Transactions]:
        return list(self._transactions.get(owner, []))


class BankNetwork:
    def __init__(self):
        # Dictionary to hold bank_name -> Bank object
        self._banks = {}
        self._ledger = InterbankLedger() # new central ledger
    
    def register(self, name: str, bank: "Bank"):
        """Register a bank into the network"""
        if name in self._banks:
            raise ValueError(f"Bank '{name}' is already registered")
        
        if any(existing is bank for existing in self._banks.values()):
            raise ValueError(f"Bank already resgitered under another name")
        self._banks[name] = bank
        print(f"Registered bank '{name}' with ID {id(bank)}")

    
    def get_bank(self, name: str) -> "Bank":
        """Retrieve a bank by name"""
        bank = self._banks.get(name)
        if not bank:
            raise KeyError(f"Bank '{name}' not found in network")
        return bank


    def transfer(self, from_bank_name: str, from_owner: str, to_bank_name: str, to_owner: str, amount: float, note: str = "Interbank Transfer"):
        """Route a transfer between two banks"""
        from_bank = self.get_bank(from_bank_name)
        to_bank = self.get_bank(to_bank_name)

        print(f"🌐 Routing transfer: {from_owner}@{from_bank_name} → {to_owner}@{to_bank_name}")

        # Do the transfer between banks
        from_bank.transfer_to_external(from_owner, to_owner, amount, other_bank=to_bank, note=note)
        
        # Record it in the central ledger
        self._ledger.record_transaction(
            from_bank_name, 
            from_owner, 
            to_bank_name, 
            to_owner, 
            amount, 
            note
        )


    def show_ledger(self):
        print("\n=== 🧾 Interbank Transaction Ledger ===")
        self._ledger.show_transactions()
    
   


from datetime import datetime

class InterbankLedger:
    def __init__(self):
        self._records = []

    def record_transaction(self, from_bank, from_owner, to_bank, to_owner, amount, note):
        entry = {
            "timestamp": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S"),
            "from_bank": str(from_bank),
            "from_owner": from_owner,
            "to_bank": str(to_bank),
            "to_owner": to_owner,
            "amount": amount,
            "note": note,
            "status": "completed"
        }
        self._records.append(entry)
        print(f"🧾 Ledger recorded: {from_bank}:{from_owner} → {to_bank}:{to_owner} | {amount}")

    def show_transactions(self):
        if not self._records:
            print("📭 No transactions recorded yet.")
            return

        print("\n=== 🧾 Interbank Transaction Ledger ===")

        # Define column headers
        headers = ["Timestamp", "From (Bank@Owner)", "To (Bank@Owner)", "Amount", "Note"]
        print("-" * 90)
        print(f"{headers[0]:<20} | {headers[1]:<25} | {headers[2]:<25} | {headers[3]:<10} | {headers[4]}")
        print("-" * 90)

        # Print each transaction record
        for t in self._records:
            from_field = f"{t['from_bank']}@{t['from_owner']}"
            to_field = f"{t['to_bank']}@{t['to_owner']}"
            print(f"{t['timestamp']:<20} | {from_field:<25} | {to_field:<25} | {t['amount']:<10.2f} | {t['note']}")

        print("-" * 90)








bank1 = Bank()
bank1.create_account("James", 81100)
# bank.deposit("Aisha", 23, note="Gift")
# bank.withdraw("Aisha", 4, note="Groceries")


bank2 = Bank()
bank2.create_account("Aisha", 81100)

# print("Bank1 accounts:", bank1._accounts.keys())
# print("Bank2 accounts:", bank2._accounts.keys())


# Create a bank network and register both
network = BankNetwork()
network.register("UBA", bank1)
network.register("GTBank", bank2)

# Perform a few transfers
network.transfer("UBA", "James", "GTBank", "Aisha", 500, note="School fees")
network.transfer("GTBank", "Aisha", "UBA", "James", 150, note="Refund")

# View all interbank transactions
network.show_ledger()


#cross-bank transfer
# bank1.transfer_to_external("James", "Aisha", 300, other_bank=bank2)
# print(bank2.get_account("Aisha"))


# print("\n-- Bank1 Transactions (Lil) --")
# for t in bank2.transaction_history("Lil"):
#     print(t)


# print("\n-- Bank1 Transactions James) --")
# for t in bank1.transaction_history("James"):
#     print(t)