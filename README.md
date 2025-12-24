Du côté serveur Java: projet ServeurBanqueJ
- créez un package imbriqué depuis le root, nommé org.server
- Créez une classe nommée BankServant et remplacez le contenu de la
classe créée par ces codes
package org.server;
import org.fimproso.OperationBancairePOA;
import org.omg.CORBA.ORB;
public class BankServant extends OperationBancairePOA {
private ORB orb;
private double amount = 2000;
public void setOrb(ORB orb){
this.orb = orb;
}
@Override
public double balance() {
return amount;
}
@Override
public void depot(double amount) {
this.amount +=amount;
}
@Override
public void retrait(double amount) {
this.amount -=amount;
}
}
- Créez une autre classe nommée CORBAServeur et remplacez le contenu de
la classe créée par ces codes
package org.server;
import org.fimproso.OperationBancaire;
import org.fimproso.OperationBancaireHelper;
import org.omg.CORBA.ORB;
import org.omg.CosNaming.NameComponent;
import org.omg.CosNaming.NamingContextExt;
import org.omg.CosNaming.NamingContextExtHelper;
import org.omg.PortableServer.POA;
import org.omg.PortableServer.POAHelper;
public class CORBAServer {
public static void main(String[] args) {
try {
ORB orb = ORB.init(args, null);
// activation du POA
POA poa =
POAHelper.narrow(orb.resolve_initial_references("RootPOA"));
poa.the_POAManager().activate();
//enregister le servant dans ORB
BankServant servant = new BankServant();
servant.setOrb(orb);
//avoir la reference du servant
org.omg.CORBA.Object ref =
poa.servant_to_reference(servant);
OperationBancaire href =
OperationBancaireHelper.narrow(ref);
// faire appel au service CORBA
org.omg.CORBA.Object objRef =
orb.resolve_initial_references("NameService");
NamingContextExt ncRef =
NamingContextExtHelper.narrow(objRef);
NameComponent path[] =
ncRef.to_name("OperationBancaire");
// demarrer la communication
ncRef.rebind(path, href);
System.out.println("Server ready and waiting...");
orb.run();
}catch(Exception e){
System.out.println("Erreur lors de l ouverture du
serveur"+e);
}
}
}
- depuis un terminal, lancez le service ORB en spécifiant son port (n’importe
quel port libre devrait fonctionner) et son adresse
orbd -ORBInitialPort 1050 -ORBInitialHost localhost
- Lancez le serveur ServeurBanqueJ. Un message d'erreur de connexion
refusée ou similaire devrait s’afficher.
- Sur la configuration du projet ServeurBanqueJ, ajoutez ces arguments:
-ORBInitialPort 1050 -ORBInitialHost localhost
Si votre ORB est sur votre machine locale, le paramètre ORBInitialHost est
optionnel.
- Lancez à nouveau le serveur ServeurBanqueJ
Un message indiquant Serveur ready and waiting devrait s’afficher sur le console.
Du côté client Java: projet ClientBanqueJ
- créez un package imbriqué depuis le root, nommé org.client
- Créez une classe nommée CorbaClient et remplacez le contenu de la classe
créée par ces codes
package org.client;
import org.fimproso.OperationBancaire;
import org.fimproso.OperationBancaireHelper;
import org.omg.CORBA.ORB;
import org.omg.CosNaming.NamingContextExt;
import org.omg.CosNaming.NamingContextExtHelper;
public class CorbaClient {
public static void main(String[] args) {
try {
ORB orb = ORB.init(args, null);
org.omg.CORBA.Object objRef =
orb.resolve_initial_references("NameService");
NamingContextExt ncRef =
NamingContextExtHelper.narrow(objRef);
OperationBancaire op =
OperationBancaireHelper.narrow(ncRef.resolve_str("OperationBancair
e"));
System.out.println("initial balance: "+op.balance());
int amount = 150;
op.depot(amount);
System.out.println("deposited: "+amount);
System.out.println("current balance: "+op.balance());
amount = 300;
op.retrait(amount);
System.out.println("withdrew: "+amount);
System.out.println("final balance: "+op.balance());
}catch(Exception e){
System.out.println("Erreur lors de l ouverture du
serveur"+e);
}
}
}
- Lancez le client ClientBanqueJ. Un message d'erreur de connexion refusée
ou similaire devrait s’afficher.
- Sur la configuration du projet ClientBanqueJ, ajoutez ces arguments:
-ORBInitialPort 1050 -ORBInitialHost localhost
- Lancez à nouveau le client ClientBanqueJ
Python
Dans les deux projets Python, exécutez la commande suivante:
omniidl -bpython OperationsBancaires.idl
Cette commande générera toutes les classes nécessaires pour implémenter l'interface
définie dans le fichier IDL.
Explications de fichiers générés
_operationBancaire_idl.py
Ce fichier contient les classes et méthodes Python correspondant aux interfaces définies
dans operationBancaire.idl.
_operationBancaire_idl__POA.py
Ce fichier contient les classes POA (Portable Object Adapter) pour les objets servants, si
vous utilisez le modèle POA.
__init__.py
des fichiers d'initialisation Python pour le module.
Du côté client Python: projet ClientBanqueP
- Créez une classe nommée CorbaClient et remplacez le contenu de la classe
créée par ces codes
import sys
from omniORB import CORBA, PortableServer
import org.fimproso# Import generated Python stubs
import CosNaming
def main(argv):
try:
# ORB initialization arguments
orb_args = ["-ORBInitRef", "NameService=corbaname::localhost:1050"]
# Initialize the ORB with arguments
orb = CORBA.ORB_init(argv + orb_args, CORBA.ORB_ID)
# Obtain a reference to the root context of the NameService using the ORB
obj = orb.resolve_initial_references("NameService")
naming_service = obj._narrow(CosNaming.NamingContext)
if naming_service is None:
print("Failed to narrow the NameService reference")
sys.exit(1)
# Resolve the Object reference from the NameService
name = [CosNaming.NameComponent("OperationBancaire", "")]
objref = naming_service.resolve(name)
# Narrow the Object reference to the appropriate type (OperationBancaire)
operation_bancaire = objref._narrow(org.fimproso.OperationBancaire)
if operation_bancaire is None:
print("Object reference is not an OperationBancaire")
sys.exit(1)
# Call methods on the OperationBancaire interface
balance = operation_bancaire.balance()
print(f"initial Balance: {balance}")
amount_to_deposit = 150.0
operation_bancaire.depot(amount_to_deposit)
print(f"deposited {amount_to_deposit}")
balance = operation_bancaire.balance()
print(f"current Balance: {balance}")
amount_to_withdraw = 300.0
operation_bancaire.retrait(amount_to_withdraw)
print(f"withdrew {amount_to_withdraw}")
balance = operation_bancaire.balance()
print(f"final Balance: {balance}")
except CORBA.Exception as e:
print(f"Error: {e}")
# Clean up
orb.shutdown(False)
orb.destroy()
if __name__ == "__main__":
main(sys.argv)
Ce client Python est configuré pour se connecter au serveur Java ServeurBanqueJ
- Lancez le client Python depuis le terminal (si tu n’as pas configurer
l'interpréteur de ton projet sur l'environnement virtuel généré lors de
l’installation de omniORB)
python CorbaClient.py
RMI
Créez deux projets Java, nommées RMIServer et RMIClient
Du côté serveur RMIServer
- créez un package imbriqué appelé org.fimproso
- Créez un package dans org.fimproso appelé rmi. Dans ce package, créez une
interface appelée OperationBancaire et remplacez son contenu par
package org.fimproso.rmi;
import java.rmi.Remote;
import java.rmi.RemoteException;
public interface OperationBancaire extends Remote {
double balance() throws RemoteException;
void retrait(double amount) throws RemoteException;
void depot(double amout) throws RemoteException;
}
-
- créez un autre package dans org.fimproso appelé server
- créez une classe dans le package server appelé BankServant et y placez le contenu
suivant
package org.fimproso.server;
import org.fimproso.rmi.OperationBancaire;
import java.rmi.RemoteException;
import java.rmi.server.UnicastRemoteObject;
public class BankServant extends UnicastRemoteObject implements
OperationBancaire {
private double amount = 3000;
public BankServant() throws RemoteException{
super();
}
@Override
public double balance() throws RemoteException {
return amount;
}
@Override
public void retrait(double amount) throws RemoteException {
this.amount -=amount;
}
@Override
public void depot(double amount) throws RemoteException {
this.amount +=amount;
}
}
- Dans le même package server, créez une autre classe nommée RMIServer et
remplacez son contenu par le contenu suivant
package org.fimproso.server;
import org.fimproso.rmi.OperationBancaire;
import java.net.MalformedURLException;
import java.rmi.Naming;
import java.rmi.RemoteException;
import java.rmi.registry.LocateRegistry;
public class RMIServer {
public static void main(String[] args) {
try {
OperationBancaire bankObject = new BankServant();
LocateRegistry.createRegistry(5099);
String url = "rmi://localhost:5099/Bank";
Naming.rebind(url, bankObject);
System.out.println("Server RMI is ready and waiting
...");
} catch (RemoteException | MalformedURLException ex) {
ex.printStackTrace();
System.out.println("Error trying to connect to
MathService object");
}
}
}
- Lancez le projet: un message devrait s’afficher indiquant que le serveur RMI is ready
et waiting.
Du côté client RMIClient
- créez un package imbriqué appelé org.fimproso
- Créez un package dans org.fimproso appelé rmi. Dans ce package, créez une
interface appelée OperationBancaire et remplacez son contenu par
package org.fimproso.rmi;
import java.rmi.Remote;
import java.rmi.RemoteException;
public interface OperationBancaire extends Remote {
double balance() throws RemoteException;
void retrait(double amount) throws RemoteException;
void depot(double amout) throws RemoteException;
}
- créez un autre package dans org.fimproso appelé client
- créez une classe dans le package client appelé RMIClient et y placez le contenu
suivant
package org.fimproso.client;
import java.net.MalformedURLException;
import java.rmi.Naming;
import java.rmi.NotBoundException;
import java.rmi.RemoteException;
import org.fimproso.rmi.OperationBancaire;
public class RMIClient {
public static void main(String[] args) {
try {
String url = "rmi://localhost:5099/Bank";
OperationBancaire operationBancaire =
(OperationBancaire) Naming.lookup(url);
System.out.println("current balance =
"+operationBancaire.balance());
operationBancaire.depot(200);
System.out.println("updated balance =
"+operationBancaire.balance());
operationBancaire.retrait(350);
System.out.println("final balance =
"+operationBancaire.balance());
} catch (NotBoundException | MalformedURLException |
RemoteException ex) {
ex.printStackTrace();
System.out.print("Error while trying to access the
server remotely");
}
}
}
- Lancez le projet client.
Connexion réseau
- Connectez vos ordinateurs sur un même réseau
- chacun ping les adresses IP des autres
- choisissez une machine comme serveur Corba, que les autres reconfigurent
les hosts et ports de leur clients Corba et se connecter au serveur choisi
(changez la machine serveur de sorte que chaque machine soit utilisée
comme serveur). Pour le client, utilisez à la fois Java et Python.
- choisissez une machine comme serveur RMI, que les autres reconfigurent les
hosts et ports de leur clients RMI et se connecter au serveur choisi (changez
la machine serveur de sorte que chaque machine soit utilisée comme
serveur)
TD pour Vendredi 7 Mars 2025 23h59
Question 1.
- Implémentez le serveur corba Python: projet ServeurBanqueP
- consommez ce serveur par les clients ClientBanqueP et ClientBanqueJ
Question 2.
Créez trois serveurs (corba Java, corba Python et RMI) et trois clients (corba java,
corba Python et RMI) implementant la manipulation de l’entité etudiant ayant comme
attributs (matricule, nom, sexe, promotion et dateNaissance). Proposez les
fonctionnalités comme:
- enregistrement d’un étudiant
- modification de sa promotion et date de naissance et
- lecture des étudiants par promotion
