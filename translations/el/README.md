> Η παρούσα είναι μηχανικά υποβοηθούμενη μετάφραση της έκδοσης 0.2.1 του GP-FCC (στα αγγλικά). Δεν έχει ακόμη αναθεωρηθεί από μηχανικό με μητρική γλώσσα την ελληνική. Το αγγλικό κείμενο είναι η μόνη αυθεντική εκδοχή. Διορθώσεις είναι ευπρόσδεκτες στη διεύθυνση https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (Έλεγχος ευέλικτης σύνδεσης)

**Μια ανοικτή προδιαγραφή που επιτρέπει σε μια χώρα να περάσει από τις αποκλειστικά σταθερές συνδέσεις δικτύου στις συμφωνίες ευέλικτης σύνδεσης.**

Έκδοση 0.2.1 · Δημόσιο σχέδιο εργασίας, υποβολή σχολίων · 10 Δεκεμβρίου 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Γιατί υπάρχει

Εργοστάσια, κέντρα δεδομένων, σταθμοί φόρτισης και αποθήκευση περιμένουν χρόνια για δυναμικότητα δικτύου. Μια συμφωνία ευέλικτης σύνδεσης επιτρέπει σε μια εγκατάσταση να συνδεθεί άμεσα, εφόσον περιορίζει την ισχύ της όταν το δίκτυο είναι επιβαρυμένο. Το δίκαιο της ΕΕ ζητά από κάθε κράτος μέλος ένα πλαίσιο για τέτοιες συμφωνίες και απαιτεί από τη συνδεδεμένη εγκατάσταση να εγκαταστήσει «σύστημα ελέγχου ισχύος πιστοποιημένο από εξουσιοδοτημένο φορέα πιστοποίησης» (οδηγία (ΕΕ) 2019/944, άρθρο 6α).

Κανένας νόμος δεν ορίζει τι πρέπει να κάνει αυτό το σύστημα ελέγχου. Το GP-FCC το ορίζει. Δίνει στις ρυθμιστικές αρχές και στους διαχειριστές συστημάτων ένα κείμενο αναφοράς, στους κατασκευαστές μία συμπεριφορά προς υλοποίηση και στους αξιολογητές μία μέθοδο δοκιμής.

## Τι περιλαμβάνει το πακέτο

| Έγγραφο | Για ποιους | Περιεχόμενο |
|---|---|---|
| [Οδηγός μετάβασης](ADOPTION.md) | Υπουργεία, ρυθμιστικές αρχές, διαχειριστές συστημάτων | Τα βήματα από τις αποκλειστικά σταθερές συνδέσεις στις ευέλικτες συμφωνίες, υπόδειγμα κειμένου αναφοράς και η θέση 12 ευρωπαϊκών συστημάτων |
| [Πρότυπο εθνικού παραρτήματος](NATIONAL_ANNEX_TEMPLATE.md) | Ρυθμιστικές αρχές, διαχειριστές συστημάτων | Οι 29 αποφάσεις που λαμβάνει μια χώρα ή ένας διαχειριστής: τιμές, διεπαφή, αξιολογητές |
| [GP-FCC 01](GP-FCC-01.md) | Κατασκευαστές, μηχανικοί εγκαταστάσεων | Λειτουργική προδιαγραφή: 25 απαιτήσεις για όρια, υποχώρηση, σφάλματα, επανεκκίνηση και τεκμήρια |
| [GP-FCC 02](GP-FCC-02.md) | Φορείς αξιολόγησης, εργαστήρια | Επίπεδα αξιολόγησης L0 έως L3, ο κανόνας απόφασης για τη μέτρηση και 7 διαδικασίες αναφοράς |
| [Κατάλογος ελέγχου προφίλ εγκατάστασης](SITE_PROFILE_CHECKLIST.md) | Διαχειριστές, ιδιοκτήτες εγκαταστάσεων | Τι πρέπει να είναι γνωστό και εγκεκριμένο πριν από την ενεργοποίηση μιας εγκατάστασης |
| [Σχήματα](https://github.com/gridpass/standards/tree/main/schemas), [δοκιμές](https://github.com/gridpass/standards/tree/main/tests), [προφίλ](https://github.com/gridpass/standards/tree/main/profiles) | Υλοποιητές | 3 σχήματα JSON, ένα μοντέλο αναφοράς εκτός σύνδεσης και 36 σενάρια δοκιμής |

## Πώς λειτουργεί, με πέντε κανόνες

1. Η εγκατάσταση έχει ένα όριο υποχώρησης που μπορεί πάντοτε να απορροφά και ένα μέγιστο που μπορεί να απορροφά μόνο με άδεια.
2. Η άδεια είναι μια παραχώρηση από τον διαχειριστή: ένα ανώτατο όριο, μια έναρξη και μια λήξη. Η νέα παραχώρηση αντικαθιστά την προηγούμενη.
3. Χωρίς έγκυρη παραχώρηση, ή όταν η σύνδεση επικοινωνίας, το ρολόι, ο μετρητής ή οι ενεργοποιητές δεν βρίσκονται σε καλή κατάσταση, το όριο είναι το όριο υποχώρησης.
4. Μετά από σφάλμα τίποτα δεν επανέρχεται αυτόματα. Απαιτούνται νέα παραχώρηση και εξουσιοδοτημένος επανοπλισμός.
5. Η συμμόρφωση κρίνεται με βάση έναν ανεξάρτητο μετρητή στο σημείο σύνδεσης και η αβεβαιότητα μέτρησης λογίζεται εις βάρος της εγκατάστασης.

Μια χώρα ορίζει τους αριθμούς (πόσο γρήγορα, πόσο ακριβώς, μέσω ποιας διεπαφής) στο εθνικό της παράρτημα. Οι κανόνες παραμένουν ίδιοι παντού, ώστε ένας ελεγκτής που αξιολογήθηκε σε μία χώρα να μπορεί να γίνει δεκτός σε άλλη.

## Κατάσταση

Πρόκειται για σχέδιο εργασίας που δημοσιεύεται για αξιολόγηση. Δεν αποτελεί ευρωπαϊκό πρότυπο, πιστοποιητικό, κώδικα δικτύου ούτε άδεια λειτουργίας.

- Περίοδος σχολιασμού: από 9 Δεκεμβρίου 2026 έως 8 Ιανουαρίου 2027. Τα σχόλια υποβάλλονται μέσω των [GitHub issues](https://github.com/gridpass/standards/issues).
- Τα 36 σενάρια αναφοράς εκτελούνται με επιτυχία. Είναι εκτός σύνδεσης και συνθετικά.
- Δεν έχει αξιολογηθεί κανένας εξοπλισμός ούτε εγκατεστημένη εγκατάσταση. Δεν υπάρχει ακόμη ανεξάρτητη υλοποίηση.
- Η έκδοση 0.2.1 προσθέτει τον οδηγό μετάβασης, το πρότυπο εθνικού παραρτήματος, τα έγγραφα διακυβέρνησης και τις μεταφράσεις. Το κανονιστικό κείμενο, τα σχήματα και οι δοκιμές παραμένουν αμετάβλητα σε σχέση με την έκδοση 0.2.
- Το πρώτο προφίλ, S1, καλύπτει ένα σημείο σύνδεσης, απορρόφηση ενεργού ισχύος, μία παραχώρηση τη φορά και σταθερό όριο υποχώρησης.

## Χρήση

Διαβάστε πρώτα τον [οδηγό μετάβασης](ADOPTION.md) αν συντάσσετε κανόνες και το [GP-FCC 01](GP-FCC-01.md) αν κατασκευάζετε εξοπλισμό.

Εκτελέστε τους ελέγχους αναφοράς με Python 3.10 ή νεότερη έκδοση:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Το μοντέλο αναφοράς είναι εργαλείο επαλήθευσης αποτελεσμάτων. Δεν πρέπει να χρησιμοποιείται για τον έλεγχο εξοπλισμού.

## Συμμετοχή

Οποιοσδήποτε μπορεί να σχολιάσει, να προτείνει αλλαγές και να συμμετέχει στις αποφάσεις με ίσους όρους. Βλ. [διακυβέρνηση](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) και [συνεισφορά](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Κάθε σχόλιο λαμβάνει δημοσιευμένη απάντηση στο [αρχείο διάθεσης σχολίων](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Οι μεταφράσεις είναι μηχανικά υποβοηθούμενες και δεν έχουν ακόμη αναθεωρηθεί από μηχανικούς με μητρική γλώσσα την αντίστοιχη. Υπερισχύει το αγγλικό κείμενο. Βλ. την [πολιτική μεταφράσεων](https://github.com/gridpass/standards/blob/main/translations/README.md) για να διορθώσετε ή να αναθεωρήσετε μία μετάφραση.

## Άδεια χρήσης

Κείμενο της προδιαγραφής, σχήματα και παραδείγματα: CC BY 4.0. Κώδικας δοκιμών αναφοράς: Apache-2.0. Βλ. [αδειοδότηση](https://github.com/gridpass/standards/blob/main/LICENSE.md).
