# TaskBoard — premières notes de sécurité

| Question | Réponse |
| --- | --- |
| Quelles données l’application traite-t-elle ? | Le titre, la description, le statut et l’identifiant de chaque tâche. La description est libre et peut contenir des informations sensibles saisies par un utilisateur. Les tâches sont conservées en mémoire et disparaissent au redémarrage. |
| Qui devrait pouvoir créer, modifier ou supprimer une tâche ? | Un utilisateur authentifié devrait pouvoir créer une tâche et modifier ou supprimer les tâches dont il est propriétaire. Pour le moment, tout client qui peut joindre l’API peut effectuer ces opérations sur toutes les tâches. |
| Quelles entrées viennent des utilisateurs ? | Le corps JSON des requêtes POST et PATCH fournit le titre, la description et le statut. Le chemin des requêtes GET, PATCH et DELETE sur une tâche contient `task_id`. L’application attribue les identifiants. |
| Quels abus sont possibles aujourd’hui ? | Les identifiants séquentiels rendent les tâches prévisibles. Un client peut lire, modifier ou supprimer des tâches faute de contrôle d’accès. Des créations répétées peuvent épuiser la mémoire, car la validation limite la taille de chaque champ mais le nombre de tâches peut croître sans limite. |
| Quels secrets pourraient apparaître plus tard ? | Le mot de passe de la base de données, la clé de signature de l’application et les jetons d’API ou de déploiement. Le fichier `.env.example` contient des valeurs fictives pour documenter la configuration. |
| Quels contrôles existent, et comment les vérifier ? | Sur `feature/task-status`, `test_invalid_create_fields` couvre les tailles, les statuts invalides et les champs inconnus. `test_invalid_patch_leaves_task_unchanged` vérifie le rejet des mises à jour invalides et la conservation des données. `test_invalid_or_unknown_task_id` vérifie la distinction entre identifiant invalide (422) et tâche absente (404). Les 33 tests passent sur cette branche. Les exclusions de fichiers locaux se vérifient avec `git check-ignore`. Sur GitHub, la règle de `main` exige une PR et une approbation. Les deux revues du TP restent à finaliser. |
| Quel contrôle automatiser ensuite ? | Exécuter `python -m pytest` à chaque PR et rendre ce contrôle obligatoire avant la fusion. Ajouter ensuite une détection de secrets dans les commits proposés. |

## Pourquoi créer `.gitignore` avant le premier `git add .` ?

Cela évite qu’un fichier local tel que `.env` soit ajouté à l’index par erreur. Une règle d’exclusion ajoutée plus tard ne retire pas un fichier déjà suivi et n’efface pas les commits où il apparaît.
