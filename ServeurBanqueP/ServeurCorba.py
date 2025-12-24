
# -*- coding: utf-8 -*-

from omniORB import CORBA, PortableServer
import CosNaming
import sys

# Import IDL generated code
import OperationsBancaires_idl
import org, org__POA

class BankServant(org__POA.fimproso.OperationBancairePOA):

    def __init__(self):
        self.amount = 2000.0

    def balance(self):
        return self.amount

    def depot(self, amount):
        self.amount += amount

    def retrait(self, amount):
        self.amount -= amount


def main():
    orb = CORBA.ORB_init(sys.argv, CORBA.ORB_ID)

    # Activate POA
    poa = orb.resolve_initial_references("RootPOA")
    poa._get_the_POAManager().activate()

    # Create servant
    servant = BankServant()
    ref = servant._this()

    # Naming Service
    objRef = orb.resolve_initial_references("NameService")
    ncRef = objRef._narrow(CosNaming.NamingContext)

    name = [CosNaming.NameComponent("OperationBancaire", "")]
    ncRef.rebind(name, ref)

    print("Serveur CORBA Python prêt et en attente...")
    orb.run()


if __name__ == "__main__":
    main()
