# TP4 : réponses aux questions « Pour réfléchir »
Imane ELMHARI

**Étape 0.** a) PRIMARY KEY : pas deux machines avec le même id. NOT NULL : la valeur est obligatoire. b) Une machine peut ne jamais avoir été révisée.

**Étape 1.** a) On aurait des relevés rattachés à une machine qui n'existe pas. b) La base reste protégée même si les données n'arrivent pas par lecture.py.

**Étape 2.** a) `SELECT * FROM machines WHERE id = 'x'; DROP TABLE releves; --'` : la table releves serait supprimée. b) Avec `with conn`, tout est annulé. Sans lui, les premières insertions restent en attente et un commit plus tard les enregistrerait.

**Étape 3.**  a) Oui, les moyennes sont identiques à celles du TP 2. Cette fois, la base a fait le calcul et Python reçoit seulement le résultat. b) Les seuils sont dans la table machines, il faut donc relier les deux tables. Au TP 2, je cherchais la fiche de la machine dans le dictionnaire machines.

**Étape 4.** a) La transaction a annulé l'UPDATE. b) La base, avec la contrainte CHECK.

**Étape 5.** a) SQLAlchemy génère le SQL ; avec echo=True il s'affiche. b) Deux requêtes : la machine, puis ses relevés. En boucle sur N machines, on obtient N+1 requêtes.

**Étape 6.** a) Les deux dépôts respectent le même comportement. b) Dans main.py, l'URL de DepotORM et un pilote MySQL ; rapport ne change pas. c) __enter__ puis __exit__, qui appelle fermer().
