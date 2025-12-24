import sys
from omniORB import CORBA
import CosNaming

# Import IDL generated code
import OperationsBancaires_idl

def main(argv):
    try:
        # ORB initialization
        orb = CORBA.ORB_init(argv, CORBA.ORB_ID)

        # Get Name Service
        obj = orb.resolve_initial_references("NameService")
        ncRef = obj._narrow(CosNaming.NamingContext)

        # Resolve object
        name = [CosNaming.NameComponent("OperationBancaire", "")]
        objref = ncRef.resolve(name)

        operation_bancaire = objref._narrow(
            OperationsBancaires_idl.OperationBancaire
        )

        if operation_bancaire is None:
            print("Reference CORBA invalide")
            return

        # Call remote methods
        balance = operation_bancaire.balance()
        print("initial Balance:", balance)

        amount = 150.0
        operation_bancaire.depot(amount)
        print("deposited:", amount)

        balance = operation_bancaire.balance()
        print("current Balance:", balance)

        amount = 300.0
        operation_bancaire.retrait(amount)
        print("withdrew:", amount)

        balance = operation_bancaire.balance()
        print("final Balance:", balance)

    except CORBA.Exception as e:
        print("CORBA Error:", e)

if __name__ == "__main__":
    main(sys.argv)

