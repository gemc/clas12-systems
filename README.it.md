<!-- TRANSLATIONS:START (managed by bin/translate) -->
**Languages:** [EN](README.md) · **IT** · [日本語](README.ja.md) · [FR](README.fr.md) · [中文](README.zh.md)
<!-- TRANSLATIONS:END -->

# Sistemi GEMC per CLAS12

[![Test][badge-test]][workflow-test]
[![ASCII Geometry Comparison][badge-ascii-geometry]][workflow-ascii-geometry]
[![Deploy][badge-deploy]][workflow-deploy]
[![Sanitize][badge-sanitize]][workflow-sanitize]
[![CodeQL Advanced][badge-codeql]][workflow-codeql]
[![Doxygen][badge-doxygen]][workflow-doxygen]
[![Binary Tarballs][badge-binary-tarballs]][workflow-binary-tarballs]
[![Nightly Dev Release][badge-dev-release]][workflow-dev-release]
[![HIPO Histos Comparison][badge-hipo-histos]][workflow-hipo-histos]
[![macOS Tarball][badge-macos-tarball]][workflow-macos-tarball]
[![Valgrind Profile][badge-valgrind-profile]][workflow-valgrind-profile]

[badge-test]: https://github.com/gemc/clas12-systems/actions/workflows/test.yml/badge.svg
[badge-ascii-geometry]: https://github.com/gemc/clas12-systems/workflows/ASCII%20Geometry%20Comparison/badge.svg
[badge-deploy]: https://github.com/gemc/clas12-systems/actions/workflows/deploy.yml/badge.svg
[badge-sanitize]: https://github.com/gemc/clas12-systems/actions/workflows/sanitize.yml/badge.svg
[badge-codeql]: https://github.com/gemc/clas12-systems/actions/workflows/codeql.yml/badge.svg
[badge-doxygen]: https://github.com/gemc/clas12-systems/actions/workflows/doxygen.yml/badge.svg
[badge-binary-tarballs]: https://github.com/gemc/clas12-systems/actions/workflows/binary_tarballs.yml/badge.svg
[badge-dev-release]: https://github.com/gemc/clas12-systems/actions/workflows/dev_release.yml/badge.svg
[badge-hipo-histos]: https://github.com/gemc/clas12-systems/actions/workflows/hipo_histos_compare.yml/badge.svg
[badge-macos-tarball]: https://github.com/gemc/clas12-systems/actions/workflows/macos_tarball.yml/badge.svg
[badge-valgrind-profile]: https://github.com/gemc/clas12-systems/actions/workflows/valgrind_profile.yml/badge.svg
[workflow-test]: https://github.com/gemc/clas12-systems/actions/workflows/test.yml
[workflow-ascii-geometry]: https://github.com/gemc/clas12-systems/actions/workflows/clas12_geo_compare.yml
[workflow-deploy]: https://github.com/gemc/clas12-systems/actions/workflows/deploy.yml
[workflow-sanitize]: https://github.com/gemc/clas12-systems/actions/workflows/sanitize.yml
[workflow-codeql]: https://github.com/gemc/clas12-systems/actions/workflows/codeql.yml
[workflow-doxygen]: https://github.com/gemc/clas12-systems/actions/workflows/doxygen.yml
[workflow-binary-tarballs]: https://github.com/gemc/clas12-systems/actions/workflows/binary_tarballs.yml
[workflow-dev-release]: https://github.com/gemc/clas12-systems/actions/workflows/dev_release.yml
[workflow-hipo-histos]: https://github.com/gemc/clas12-systems/actions/workflows/hipo_histos_compare.yml
[workflow-macos-tarball]: https://github.com/gemc/clas12-systems/actions/workflows/macos_tarball.yml
[workflow-valgrind-profile]: https://github.com/gemc/clas12-systems/actions/workflows/valgrind_profile.yml

CLAS12 GEMC Systems contiene l'implementazione GEMC3 dei sistemi geometrici dei rivelatori CLAS12 e dei
relativi plugin specifici. È il repository dedicato a CLAS12 che affianca l'applicazione GEMC principale e l'API
Python per la geometria:

- [`gemc/src`](https://github.com/gemc/src) fornisce l'applicazione C++ GEMC, l'integrazione con Geant4, i
  caricatori di geometria SQLite/ASCII/CAD/GDML, l'infrastruttura per i plugin dinamici, gli streamer e l'ambiente
  `pygemc` incluso.
- [`gemc/pygemc`](https://github.com/gemc/pygemc) fornisce l'API Python usata per definire geometria e materiali,
  scrivere i database GEMC, visualizzare l'anteprima della geometria con PyVista ed esportare scene VTK.js.
- [`gemc/home`](https://github.com/gemc/home) contiene il sito web pubblico di GEMC, le pagine di installazione,
  i tutorial, gli esempi e le risorse generate per la documentazione.

<br/>

## Ambito attuale

Questo repository è in fase di migrazione attiva da [`gemc/clas12Tags`](https://github.com/gemc/clas12Tags).

| Sistema  | Stato                     | Note                                                  |
|---------|---------------------------|-----------------------------------------------------|
| `beamline` | geometria passiva      | In arrivo nella prossima release: mesh native e CAD |
| `dc`    | geometria e plugin        | Usa coatjava come sorgente della geometria          |
| `ec`    | geometria e plugin        | Usa coatjava e il plugin condiviso `ecal`           |
| `field` | plugin                    | Campo magnetico mappato CLAS12 tramite la libreria cMag |
| `ft`    | geometria e plugin        | In arrivo nella prossima release: FTCAL, FTHODO e FTTRK |
| `ftof`  | geometria e plugin        | Usa coatjava come sorgente della geometria          |
| `ltcc`  | geometria e plugin        | Geometria nativa e CAD con superfici ottiche        |
| `magnets` | geometria passiva      | In arrivo nella prossima release: solenoide e tutta la geometria CAD |
| `rich` | geometria e plugin | In arrivo nella prossima release: CAD originale e digitizzazione ottica |
| `pcal`  | geometria e plugin condiviso | Usa coatjava e il plugin condiviso `ecal`        |


<br/>

## GEMC

Il repository GEMC principale, [`gemc/src`](https://github.com/gemc/src), gestisce il comportamento a runtime.
Questo comprende:

- la costruzione di solidi, volumi logici e posizionamenti fisici di Geant4
- i plugin C++ dinamici
- la generazione degli eventi, i rivelatori sensibili e gli streamer di output

Questo repository gestisce gli input specifici di CLAS12 per tale runtime:

- la geometria dei rivelatori, le definizioni dei materiali,
- le mappature di run e variazioni necessarie per riprodurre la geometria CLAS12
- la validazione rispetto alla geometria e all'output di riferimento di GEMC2 per CLAS12

Il repository [`gemc/pygemc`](https://github.com/gemc/pygemc) definisce l'API Python.

> **Compilazione da zero — non occorre un'installazione preesistente di GEMC.** A partire dalla prossima
> release, i sistemi CLAS12 possono essere compilati e installati in un ambiente con il solo Geant4 (per esempio
> un'immagine `ghcr.io/gemc/g4install`) **senza GEMC presente**: quando non viene trovata un'installazione di
> GEMC, il processo di build lo compila automaticamente dal sottoprogetto `gemc` e lo installa nello stesso
> prefisso. GEMC viene individuato in questo ordine — un `-Duse-gemc-location=<dir>` esplicito, poi un GEMC già
> installato (pkg-config o il binario `gemc` nel `PATH`) e infine il sottoprogetto compilato dai sorgenti.
> **Geant4 non viene mai compilato**: deve essere già disponibile, altrimenti la configurazione fallisce.
> Tutti i workflow CI basati su container usano questa procedura sulle immagini g4install per le distribuzioni
> supportate.

<br/>

## Flusso di lavoro della geometria

Ogni sistema di rivelatori è autonomo e si trova in `geometry_src/<system>`.

In arrivo nella prossima release: [RICH](geometry_src/rich/README.md) importa tutte e tre le configurazioni,
i PMT e gli specchi sferici nativi e 228 mesh CAD invariate. Include le proprietà ottiche dell'aerogel, il
plugin dell'elettronica H8500/H12700, la CI per il confronto della geometria e i confronti HIPO di riferimento
con e senza campo.

In arrivo nella prossima release: ogni rivelatore memorizza in SQLite geometria, materiali e specchi ottici con
`variation=default`, selezionati in base al numero di run. Le etichette nel file `variations.py` di ciascun
rivelatore selezionano gli input di generazione e assegnano i nomi alle esportazioni ASCII; non sono chiavi di
variazione SQLite. Questa convenzione si applica anche ai sistemi CAD associati. Rigenera i database esistenti,
lascia ogni sistema della scheda di configurazione alla variazione predefinita e modifica `runno` per
selezionare un'altra configurazione.

Tutti gli script di esecuzione dei rivelatori usano le funzioni condivise di pulizia dei bank e di indicizzazione
dei run in `geometry_src/clas12_common.py`. I costruttori CAD pubblicano tramite `build_cad(configuration)` e
usano la configurazione fornita sia per l'output SQLite sia per quello ASCII. Il sistema CAD associato a LTCC
ora usa `factory: sqlite`, come le altre importazioni CAD SQLite.

In arrivo nella prossima release: [magnets](geometry_src/magnets/README.md) fornisce il solenoide nativo e
39 posizionamenti CAD da 20 file STL, con posizionamenti passivi e le tre configurazioni di run di GEMC2.
Le sei membrane posteriori della regione 1 della DC e i sei supporti ora appartengono alla
[DC](geometry_src/dc/README.md), e ciascun gruppo usa un file STL e cinque copie passive. Le schermature
duplicate `DSShield*` e `apex` sono fornite dal sistema beamline. Le piastre a monte e a valle e le camicie da
vuoto mantengono i nomi originali come mesh ottimizzate separate, con i fori degli elementi di fissaggio chiusi.

In arrivo nella prossima release: l'importazione della beamline preserva la geometria nativa di GEMC2 e fornisce
49 file STL, incluse le tre alternative del magnete trasverso. Ventuno risorse della beamline hanno
triangolazioni ridotte; il mozzo e l'adattatore sono rinominati
`Apex_Shield_Hub` e `Beamline_Adapter_1`. Le altre 28 mesh mantengono i byte originali, incluso il
riempimento in piombo della schermatura di uscita, già a bassa risoluzione, del quale vengono preservati i giochi
ridotti rispetto all'involucro. Le tre mesh del regolatore FT sono sostituite da un unico `ft_adjuster`
semplificato, con un volume corrispondente a quello dell'unione di riferimento.
I nove bulloni della schermatura interna usano i nomi da `FTInnerShieldAndFlange_Bolt1` a `Bolt9`, con gambi lisci
e teste semplificate che rispettano i rispettivi volumi di rame e lasciano spazio rispetto alla schermatura.
L'assieme della schermatura interna e della flangia è rinominato `FTInnerShieldAndFlange`, preservandone la cavità interna.
La flangia esterna è rinominata `FTOuterFlange` e semplificata chiudendo i dodici fori per i bulloni.
Il supporto esterno è rinominato `FTOuterMount`, riparato e sagomato per evitare interferenze con la flangia esterna.
La schermatura interna FT a valle è rinominata `FTInnerShield`, con i fori dei bulloni chiusi,
entrambe le facce della flangia lisce e le scanalature longitudinali mantenute.
Il cono di Moller è rinominato `moller_cone`, con i fori superficiali chiusi e l'apertura allargata per evitare
interferenze con la schermatura interna FT a valle. Non è presente alcun plugin di digitizzazione per i volumi sensibili.
Vedi le [note sulla beamline](geometry_src/beamline/README.md) per
le variazioni, le schede di configurazione,
i controlli di qualità delle mesh, il benchmark con primari corrispondenti e gli avvisi residui sulle mesh grezze.

Una tipica directory di sistema contiene:

| File                                         | Ruolo                                                                                 |
|----------------------------------------------|--------------------------------------------------------------------------------------|
| `<system>.py`                                | Script principale eseguibile; crea `autogeometry()` e pubblica materiali e volumi |
| `geometry.py`                                | Codice di costruzione della geometria                                                |
| `materials.py`                               | Definizioni dei materiali del sistema                                                |
| `variations.py`                              | Mappatura opzionale di run e variazioni                                              |
| `<system>.yaml`                              | Scheda di configurazione GEMC per esecuzioni locali rapide                           |
| `../coatjava_factories/CoatjavaFactory.java` | Interfaccia opzionale con coatjava per i servizi di geometria Java                    |
| `plugin/meson.build`                         | Registrazione opzionale di un plugin C++ per la digitizzazione o altre estensioni a runtime |

Lo script principale dovrebbe essere eseguibile e avviabile direttamente dalla sua directory:

```shell
cd geometry_src/dc
./dc.py 
```

Usa le opzioni PyVista di `pygemc` quando un sistema è pronto per l'ispezione visiva:

```shell
./dc.py -pvb
```

Esegui GEMC con la scheda di configurazione locale:

```shell
gemc dc.yaml
gemc dc.yaml -gui
```

Le righe relative alla geometria sensibile selezionano il plugin a runtime tramite il campo `digitization` del
volume. La chiave opzionale `digitization` in una voce YAML `gsystem` ha uno scopo più circoscritto: indica a
GEMC quale plugin con nome diverso interrogare prima di analizzare le opzioni, come quando i sistemi `ec` e
`pcal` condividono `ecal.gplugin`. FT ha tre nomi per la geometria sensibile (`ft_cal`, `ft_hodo` e `ft_trk`),
quindi il suo YAML mantiene una semplice voce `name: ft`. Il plugin `ft.gplugin`, dedicato alle sole opzioni,
registra tutti e tre i domini durante l'interrogazione iniziale; il caricamento della geometria individua e
carica poi i tre digitizzatori a partire dalle righe sensibili.

<br/>

## Controlli di riferimento

Usa `scripts/compare_ascii_databases.py` per confrontare i database ASCII GEMC3 generati (geometria e
materiali) con i file di riferimento corrispondenti di
[`gemc/clas12Tags`](https://github.com/gemc/clas12Tags):

```shell
scripts/compare_ascii_databases.py dc
```

Senza argomenti che specifichino i sistemi, lo script verifica ogni implementazione locale
`geometry_src/<system>/<system>.py`. Lo script mappa le colonne ASCII di GEMC2 e GEMC3 su campi geometrici
comuni — nome, volume madre, posizione, rotazione, solido, dimensioni, materiale, digitizzazione (`sensitivity`
di GEMC2) e identificatore (`identifiers` di GEMC2, espanso nella forma canonica `name=value`) — e confronta
solo i valori di questi campi per nome del volume, così che le differenze di formattazione e di ordine delle
colonne non nascondano corrispondenze effettive della geometria. I materiali vengono confrontati allo stesso
modo per nome del materiale (densità, componenti, proprietà ottiche e di scintillazione), per i sistemi che
definiscono materiali personalizzati. Le rappresentazioni numeriche e l'ordine degli array dei policoni di
GEMC2/GEMC3 vengono normalizzati prima del confronto.

Quando un campo differisce, lo script stampa le discrepanze a livello di campo e termina con codice di uscita
`1`; un'esecuzione con corrispondenza completa termina con codice di uscita `0`.

<br/>

## Posizionamento e rotazioni

GEMC3 supporta entrambe le convenzioni di posizionamento di Geant4 tramite `GVolume.g4placement_type`:

| Valore    | Significato                                                                            |
|-----------|----------------------------------------------------------------------------------------|
| `active`  | Comportamento GEMC3 predefinito; usa `G4Transform3D(rotation, translation)`            |
| `passive` | Comportamento compatibile con GEMC2/clas12Tags; usa `G4PVPlacement(rotation, translation, ...)` |

I volumi dei rivelatori CLAS12 migrati da GEMC2 dovrebbero usare la convenzione di posizionamento passivo:

```python
gvolume.g4placement_type = "passive"
```

Mantieni nel database l'ordine delle rotazioni ordinate. Ad esempio, non appiattire:

```text
ordered: yxz, 0*deg, 0*deg, 6*deg
```

GEMC applica le rotazioni ordinate nell'ordine specificato. Questo è necessario per la DC e si prevede sia
rilevante per gli altri sistemi CLAS12 migrati da `clas12Tags`.

<br/>

## Coatjava

Alcuni sistemi CLAS12 usano coatjava affinché la geometria di simulazione segua lo stesso servizio di geometria
Java usato per la ricostruzione. Questo repository mantiene una copia locale di coatjava in `geometry_src`:

```shell
./geometry_src/install_coatjava.sh -l
```

La configurazione di Meson installa coatjava automaticamente se `geometry_src/coatjava` è assente. La CI e le
immagini Docker devono prima fornire i prerequisiti:

- Java
- Maven
- git-lfs
- jq

Gli script di supporto sono:

| Percorso                           | Scopo                                                             |
|------------------------------------|-------------------------------------------------------------------|
| `geometry_src/install_coatjava.sh` | Installa la copia locale di coatjava                              |
| `ci/install_coatjava_deps.sh`      | Installa Java, Maven, git-lfs e jq nelle immagini CI supportate   |
| `ci/setup_coatjava.sh`             | Script di supporto CI che installa i prerequisiti e poi coatjava se necessario |

Non rimuovere un'installazione coatjava esistente a meno che non venga esplicitamente richiesto il flag di reset.

In arrivo nella prossima release: la configurazione verifica che il file installato
`lib/clas/coat-libs*.jar` esista. Un checkout dei sorgenti lasciato da una compilazione fallita viene segnalato
come incompleto anziché come già installato. Esamina `build_coatjava.log` per individuare l'errore di
compilazione prima di riprovare con `-r`. Il reset funziona anche con Bash 3.2 di macOS quando non esistono copie
di JAR al livello superiore. Gli errori dei certificati TLS di Maven richiedono un trust store Java funzionante;
il reset del checkout non li risolve.

In arrivo nella prossima release: su macOS con Maven che usa JDK 23 o successivo, il programma di installazione
usa il portachiavi dei certificati radice di sistema per le connessioni HTTPS di Maven. Questo risolve gli errori
della catena di certificati JLab quando la CA richiesta è considerata attendibile da macOS ma è assente
dall'archivio delle CA incluso nel JDK. La verifica TLS rimane abilitata. Le impostazioni esplicite del trust
store in `MAVEN_OPTS`, `JAVA_TOOL_OPTIONS`, `JDK_JAVA_OPTIONS` o nel file `.mvn/jvm.config` del checkout hanno
la precedenza; i JDK precedenti e gli altri sistemi operativi mantengono i valori predefiniti.
Vedi la documentazione Oracle sul
[provider di sicurezza Apple][coatjava-apple-ca] e sulle [impostazioni del trust store JSSE][coatjava-jsse-ca].

[coatjava-apple-ca]:
  https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html
[coatjava-jsse-ca]:
  https://docs.oracle.com/en/java/javase/25/security/java-secure-socket-extension-jsse-reference-guide.html

<br/>

## Compilazione e test

Questo repository viene compilato con Meson e usa le dipendenze GEMC e Geant4 configurate in `meson/`.

Solo **Geant4** deve essere già presente (carica il relativo modulo / rendi disponibile `geant4-config` nel
`PATH`). GEMC **non** deve essere preinstallato: se non viene trovato, viene compilato dal sottoprogetto `gemc`
e installato nello stesso `--prefix`. Questo permette di installare i sistemi CLAS12 da zero in un ambiente con
il solo Geant4 (vedi il riquadro nella sezione [GEMC](#gemc)).

In arrivo nella prossima release: il sottoprogetto pygemc gestisce entrambi gli ambienti Python e installa le
relative dipendenze durante `meson install`, sia che GEMC sia già installato sia che venga compilato come
sottoprogetto. Sono supportate le versioni di Python 3.10-3.14 e `pymeshlab` rimane obbligatorio.

Configura, compila ed esegui i test:

```shell
meson setup build --prefix="$PWD/install"
meson compile -C build
meson install -C build
meson test -C build --suite clas12 --print-errorlogs
```

**Test CLAS12 e test del core GEMC.** I test propri di questo repository appartengono tutti alla suite
`clas12` (generazione della geometria, costruzione dei rivelatori in GEMC, connettività CCDB e controlli SRO),
motivo per cui il comando sopra e la CI (`ci/build.sh`) eseguono `--suite clas12`. I test del **core** GEMC
appartengono a `gemc/src` e non fanno parte di questo repository: quando GEMC viene compilato qui come
sottoprogetto `gemc`, non registra **nessuno** dei propri test — questi verificano il GEMC non installato
presente nell'albero di build e sono responsabilità della CI di `gemc/src`. Un semplice `meson test -C build`
qui esegue quindi solo la suite `clas12`; la sede di riferimento per eseguire la suite del core GEMC è il
repository [`gemc/src`](https://github.com/gemc/src) stesso. (L'opzione `-Dinclude-subproject-tests=true`
regola gli altri sottoprogetti inclusi — CCDB, HIPO, clas12-cmag — non GEMC.)

In arrivo nella prossima release: ogni rivelatore ha uno smoke test `gemc_<system>` nelle suite `clas12` e
`gemc`. Dopo la generazione della geometria, il test avvia il GEMC installato, costruisce la geometria nativa e
CAD e carica i plugin del rivelatore con zero eventi e nessun campo magnetico, in una directory temporanea
isolata. Una volta che i test di geometria hanno popolato `build/clas12.db`, riesegui solo la costruzione con
`meson test -C build --suite gemc --print-errorlogs`. Quando GEMC viene compilato come sottoprogetto,
installalo prima dei test affinché l'eseguibile disponga della struttura di directory richiesta a runtime.

Per riutilizzare un'installazione GEMC esistente invece di compilarla, passa `-Duse-gemc-location=<dir>` (o metti
il relativo binario `gemc` nel `PATH`).

Un GEMC installato ha la precedenza anche quando `subprojects/gemc` è un collegamento simbolico a un checkout
locale dei sorgenti. In questa configurazione, ricompilare CLAS12 non ricompila il core. Per includere le
modifiche al core, compila e installa prima il repository di origine di GEMC, poi ricompila CLAS12. Per il
checkout nella directory adiacente `../src`:

```shell
meson compile -C ../src/build
meson install -C ../src/build
```

Usa queste opzioni indipendenti per riutilizzare installazioni di librerie esistenti e mappe di campo magnetico.
Le tre opzioni per le librerie e il valore predefinito configurato per il plugin del campo sono in arrivo nella
prossima release.

| Opzione Meson | Percorso da fornire |
| --- | --- |
| `-Duse-gemc-location=<dir>` | Prefisso di installazione di GEMC |
| `-Duse-ccdb-location=<dir>` | Prefisso di installazione di CCDB |
| `-Duse-hipo-location=<dir>` | Prefisso di installazione di HIPO |
| `-Duse-clas12-cmag-location=<dir>` | Prefisso di installazione di clas12-cmag |
| `-Duse-fields-location=<dir>` | Directory contenente le mappe del campo magnetico CLAS12 |

Ad esempio, per riutilizzare tutte e quattro le risorse:

```shell
meson setup build --prefix="$PWD/install" \
  -Duse-ccdb-location=/absolute/path/to/ccdb \
  -Duse-hipo-location=/absolute/path/to/hipo \
  -Duse-clas12-cmag-location=/absolute/path/to/clas12-cmag \
  -Duse-fields-location=/absolute/path/to/magfield
```

Ogni opzione è vuota per impostazione predefinita e può essere impostata indipendentemente. Un'opzione di
libreria vuota preserva la configurazione delle dipendenze esistente. Il percorso fornito per una libreria deve
essere assoluto e consente di saltare quel sottoprogetto; le installazioni non valide fanno fallire la
configurazione. Gli header sono attesi in `include/` (anche `includes/` per le installazioni meno recenti di
clas12-cmag) e le librerie in `lib/` o `lib64/`. L'opzione `-Dprefer_static=true` di Meson preferisce le
librerie statiche quando entrambi i tipi sono installati; le librerie statiche usate dai plugin devono essere
compilate con codice indipendente dalla posizione. Un'installazione di CCDB richiede gli strumenti di sviluppo
del client MySQL/MariaDB e SQLite; un'installazione di HIPO richiede i pacchetti di sviluppo LZ4 e fmt.
Le installazioni esterne non vengono copiate da `meson install`.

Con `-Duse-fields-location=<dir>`, non viene scaricata né installata alcuna mappa e il plugin del campo usa
quella directory per impostazione predefinita. Un parametro `dir` esplicito del campo ha comunque la precedenza.
Quando l'opzione è vuota, le mappe provengono dal sottoprogetto git-lfs `magfield` e vengono installate in
`<prefix>/fields`; il plugin individua quella directory rispetto alla propria posizione di installazione.
Lo scaricamento delle mappe richiede git-lfs.

GEMC stesso viene individuato con un criterio analogo. `-Duse-gemc-location=<dir>` usa il GEMC installato in quel
prefisso assoluto, nel quale è atteso `lib/pkgconfig/gemc.pc`. Quando l'opzione è vuota, viene usato un GEMC già
installato se individuato tramite pkg-config o il binario `gemc` nel `PATH`; altrimenti il sottoprogetto `gemc`
viene compilato dai sorgenti. Geant4 non viene mai compilato: deve essere già disponibile (carica il modulo
Geant4 prima della configurazione) e la configurazione fallisce se è assente.

In arrivo nella prossima release: il CCDB incluso usa SQLite di sistema tramite `ccdb_system_sqlite.patch`,
evitando la propria amalgamazione SQLite privata. I checkout esistenti del sottoprogetto CCDB privi delle patch
devono essere aggiornati prima di ricompilare:

```shell
meson subprojects purge --confirm ccdb
```

Poi configura una directory di build pulita affinché Meson scarichi CCDB e applichi le patch del wrap.

I test di geometria eseguono ogni sistema Python registrato e scrivono il database SQLite combinato:

```shell
meson test -C build geometry_dc --print-errorlogs
sqlite3 build/clas12.db "select system, variation, run, count(*) from geometry group by 1,2,3;"
```

Il registro dei sistemi CLAS12 si trova attualmente in `meson.build`:

```meson
clas12_systems = [
    'beamline',
    'dc',
    'ec',
    'ft',
    'ftof',
    'ltcc',
    'magnets',
    'pcal',
]
```

Aggiungi il nome di un rivelatore a questo elenco solo quando `geometry_src/<system>/<system>.py` è pronto a
generare geometria GEMC valida.

<br/>

## Costanti di calibrazione CCDB

I plugin di digitizzazione dei rivelatori (`dc`, `ecal`, `ft_cal`, `ft_hodo`, `ftof`, `ltcc`) caricano le
costanti di calibrazione da CCDB. Per impostazione predefinita si connettono al database JLab all'indirizzo
`mysql://clas12reader@clasdb.jlab.org/clas12`; imposta la variabile d'ambiente
`CCDB_CONNECTION` per indicare un server diverso o uno snapshot SQLite locale
(`sqlite:///path/to/ccdb.sqlite`). Si tratta del database CCDB, non del database dei rivelatori GEMC2
`clas12.sqlite` — usare quest'ultimo restituisce costanti vuote. In caso di qualsiasi errore CCDB (host
irraggiungibile, database errato, tabella vuota), i plugin ora interrompono il run con un errore chiaro invece di
produrre silenziosamente output digitizzato vuoto.

### Connettore MariaDB e MySQL a confronto (macOS)

La libreria client CCDB richiede attenzione su macOS. L'account `clas12reader` si autentica con
`mysql_native_password`, uno schema che Oracle ha **rimosso** dalla libreria client MySQL nella versione 9.0
(è basato su SHA1 ed era deprecato per motivi di sicurezza). Un CCDB collegato a MySQL 9.x non può quindi
autenticarsi a clasdb e fallisce al momento della connessione — questa è una limitazione della libreria client,
non un bug di CCDB, e nessuna modifica ai sorgenti di CCDB può ripristinare una funzionalità esclusa dalla
libreria in fase di compilazione. Installa un connettore che la fornisca ancora:

```shell
brew install mariadb-connector-c   # preferred: maintained; supports native_password and caching_sha2_password
# or
brew install mysql-client@8.4      # Oracle LTS that still ships native_password
```

La build Meson seleziona automaticamente il connettore CCDB (`meson/meson.build`), preferendo, nell'ordine,
`mariadb-connector-c`, `mysql-client@8.4`, `mysql-client` e infine `mysql`, così che una build pulita si
colleghi a un client funzionante senza dover ripetere manualmente il linking. Se è installato solo MySQL 9.x,
CCDB viene comunque compilato, ma la connessione a clasdb fallisce con un errore chiaro finché non viene
installato un connettore compatibile (o l'account del server non migra a `caching_sha2_password`).

Esiste un secondo problema indipendente, specifico di MariaDB: `mariadb-connector-c` **impone TLS per
impostazione predefinita**, mentre clasdb funziona senza SSL, quindi una build MariaDB con la configurazione
predefinita fallisce con `Error 2026 (SSL is required, but the
server does not support it)`. Al sottoprogetto `ccdb` viene applicata una patch (tramite
`subprojects/ccdb.wrap` `diff_files` → `subprojects/packagefiles/ccdb_ssl_no_enforce.patch`) per disabilitare
l'obbligo di TLS quando viene compilato con MariaDB, allineandosi al comportamento predefinito di libmysqlclient
di Oracle, che consente il ripiego su una connessione in chiaro. La patch è protetta da `#ifdef LIBMARIADB`,
quindi non ha effetto sui client MySQL/Oracle (che hanno rimosso quell'opzione e comunque non impongono TLS).
Con questa modifica, `mariadb-connector-c` si connette a clasdb ed è il connettore consigliato.

<br/>

## Percorso dei plugin

I plugin dei sistemi CLAS12 vengono installati come librerie condivise `.gplugin` in `<prefix>/lib/`. GEMC
individua i plugin cercando, nell'ordine: `GEMC_PLUGIN_PATH`, le proprie directory `lib/` e `build/`, poi il
percorso di ricerca delle librerie dinamiche del sistema operativo (`LD_LIBRARY_PATH` su Linux,
`DYLD_LIBRARY_PATH` su macOS).

La configurazione più semplice consiste nell'installare i sistemi CLAS12 nello stesso prefisso di GEMC, così
che le librerie `.gplugin` si trovino nella directory `lib/` in cui GEMC esegue già la ricerca, senza richiedere
variabili a runtime. Il prefisso di GEMC si trova un livello sopra la directory `bin/`, quindi può essere
ricavato a partire da `command -v gemc`:

```shell
meson setup build --prefix="$(dirname "$(dirname "$(command -v gemc)")")"
meson install -C build
gemc dc.yaml
```

Se GEMC è nel `PATH` ma viene configurato un prefisso diverso, Meson stampa un avviso durante la configurazione.
In quel caso imposta `GEMC_PLUGIN_PATH` alla directory delle librerie dei sistemi CLAS12 prima di eseguire
`gemc`:

```shell
export GEMC_PLUGIN_PATH=$(pkg-config --variable=plugindir clas12-systems)
gemc dc.yaml
```

Oppure passa il percorso sulla riga di comando:

```shell
gemc dc.yaml -plugin_path=/path/to/clas12-systems/lib
```

Se un plugin non viene trovato, GEMC stampa il valore attuale di `GEMC_PLUGIN_PATH` accanto all'errore per
facilitare la diagnosi dei problemi di percorso.

Il prefisso di installazione di una build Meson espone la directory dei plugin tramite un file pkg-config:

```shell
# After: meson install -C build --prefix=/my/clas12/prefix
export PKG_CONFIG_PATH=/my/clas12/prefix/lib/pkgconfig:$PKG_CONFIG_PATH
export GEMC_PLUGIN_PATH=$(pkg-config --variable=plugindir clas12-systems)
```

<br/>


## Modello di build dei plugin

I plugin di sistema usano uno schema basato su un registro:

1. Un file `geometry_src/<system>/plugin/meson.build` specifico del rivelatore aggiunge dizionari a `clas12_plugins`.
2. Il `meson.build` di livello superiore è l'unico punto che trasforma queste voci in librerie condivise installate.
3. I plugin GEMC installati devono usare il suffisso `.gplugin`.

Questo mantiene coerente l'installazione dei plugin tra i sistemi CLAS12 ed evita che ogni rivelatore definisca
una propria logica di build.

### Modelli dei messaggi di log

In arrivo nella prossima release: il logging dei plugin usa l'API `GLogger` basata su messaggi completi.
Mantieni unita la frase in inglese e passa i valori tramite segnaposto numerati:

```cpp
log->info(1, "Loaded %1 constants for run %2.", count, runno);
```

`debug`, `warning`, `error` e `critical` usano le stesse regole per i segnaposto. Ricompila i plugin con gli
header GEMC corrispondenti; le precedenti chiamate basate sulla concatenazione devono essere migrate. Il testo
diagnostico dinamico può essere passato come valore con `log->warning("%1", text)` affinché i suoi segni di
percentuale rimangano letterali.

Il catalogo inglese generato si trova in `translations/en.yaml`; `translations/catalog.yaml` seleziona i
sorgenti dei plugin di origine. Rigeneralo o verificalo usando l'estrattore condiviso dall'albero dei sorgenti
GEMC nella directory adiacente:

```shell
../src/build/subprojects/pygemc/python_env/bin/python ../src/ci/extract_messages.py extract --root .
../src/build/subprojects/pygemc/python_env/bin/python ../src/ci/extract_messages.py extract --root . --check
../src/build/subprojects/pygemc/python_env/bin/python ../src/ci/extract_messages.py validate-tree --root .
```

Modifica i messaggi inglesi nel codice C++, anziché nel catalogo generato. Vedi la
[guida al catalogo](https://github.com/gemc/src/blob/main/translations/README.md) per la validazione delle traduzioni.
Il logging a runtime seleziona la lingua automaticamente; `-language=it` seleziona l'italiano e `-language=en`
forza l'inglese. I messaggi mancanti mantengono il testo inglese. Meson installa i cataloghi dei plugin in
`<prefix>/share/gemc/translations/clas12`; i percorsi di ricerca dei plugin esistenti rendono disponibili i
cataloghi in altri prefissi di installazione. Ricompila i plugin con gli header GEMC corrispondenti e la nuova
libreria `glogging`. Il workflow condiviso Claude/Codex genera i cataloghi delle lingue tramite il job cron
esistente dei giorni feriali; la voce `gemc/clas12-messages` usa lotti validati e riprendibili e tiene traccia
del commit git dei sorgenti. Il workflow Test valida inoltre ogni catalogo generato senza agenti, verificando i
file di lingua richiesti, le chiavi, i segnaposto, le sequenze di escape dei segni di percentuale e gli spazi
bianchi. Per i messaggi mancanti viene riportata la copertura, con ripiego sull'inglese; l'accuratezza della
traduzione rimane parte della revisione degli agenti.

<br/>

## Campo magnetico

CLAS12 usa un campo magnetico **mappato** — le mappe misurate del campo del solenoide e del toroide — anziché un
modello analitico. Il campo è fornito dal plugin `gfieldclas12-cmag` in `plugins/field/`, che legge le mappe
binarie del solenoide e del toroide di CLAS12 tramite la libreria
[cMag](https://github.com/JeffersonLab/clas12-cmag) di David Heddle (il sottoprogetto `clas12-cmag`) e
restituisce il campo risultante in ogni punto del passo di simulazione.

Il campo viene configurato con il nodo generico `gfields` del core GEMC, selezionando questo plugin con
`type: clas12-cmag`:

```yaml
gfields:
  - name: clas12
    type: clas12-cmag
    solenoid: Symm_solenoid_r601_phi1_z1201_13June2018
    torus: Symm_torus_r2501_phi16_z251_24Apr2018
    solenoid_scale: 1
    torus_scale: 1

global_field: clas12
```

Il valore `global_field` è il nome del campo configurato (`clas12` sopra), non i nomi delle mappe del solenoide
e del toroide. I nomi delle mappe e i fattori di scala per ciascuna mappa appartengono alla voce `gfields`.
Questo sostituisce lo stile GEMC2 `global_field: Symm_solenoid_...:Symm_torus_...` e i vecchi destinatari
predefiniti dei fattori di scala `binary_torus` / `binary_solenoid` con i parametri espliciti `torus`,
`solenoid`, `torus_scale` e `solenoid_scale`.

Qualsiasi chiave scalare aggiuntiva (spostamenti per ciascuna mappa, origine/rotazione complessiva,
`interpolation`) viene inoltrata al plugin senza modifiche.

Le mappe del campo provengono dal sottoprogetto git-lfs `magfield` e vengono copiate in `<prefix>/fields` durante
`meson
install` (vedi `meson/install_fields.py`); il plugin le legge dalla directory `fields` installata accanto ad
esso (`<plugin_dir>/../fields`). La configurazione con `-Duse-fields-location=<dir>` salta il sottoprogetto e
usa invece una directory di mappe esistente (non viene clonato né installato nulla). A runtime non occorre
alcuna variabile d'ambiente `FIELD` o `FIELD_DIR`; un parametro `dir` esplicito può specificare una posizione
diversa.

<br/>

## Lettura in streaming (SRO)

**In arrivo nella prossima release.** I sistemi CLAS12 possono emettere frame di lettura in streaming (SRO) nel
formato binario DAQ di JLAB, in alternativa o in aggiunta al normale output degli eventi. GEMC gestisce lo
streamer generico `sro`; un plugin di sistema fornisce i payload esportando una `GSROImplementationFactory`
accanto al proprio digitizzatore. Attualmente solo **FT-Cal** fornisce payload SRO (tramite `ft_cal.gplugin`);
gli altri digitizzatori FT mantengono il normale output senza un modello SRO.

Attiva SRO dalla riga di comando selezionando il formato streamer `sro` e il plugin che fornisce i payload e
assegnando all'acquisizione una larghezza temporale dell'evento diversa da zero:

```shell
gemc geometry_src/ft/ft.yaml -n=10000 \
  -gstreamer='[{format: sro, filename: ftcal_sro, implementation: ft_cal}]' \
  -eventTimeWidth='10*ns'
```

- `format: sro` seleziona lo streamer SRO di GEMC; `implementation: ft_cal` indica il plugin che produce i
  payload; `filename` è il nome base dell'output.
- `-eventTimeWidth` imposta la distanza temporale tra eventi consecutivi sulla linea temporale dell'acquisizione.
  Il valore predefinito zero impedisce l'esecuzione SRO, quindi deve essere impostato esplicitamente (il `10*ns`
  sopra è un esempio, non un parametro misurato del fascio CLAS12). Le esecuzioni con output ordinario non lo
  richiedono.
- I file di output vengono scritti per ciascun crate come `<basename>_r<resolved_run>_crate<crate>.ev`;
  riutilizzare lo stesso nome base e lo stesso run li sovrascrive.

Il componente di registrazione iniziale FT `ft.gplugin` fornisce le opzioni per `ft_cal.gplugin`, quindi non
occorre alcun nodo aggiuntivo per le opzioni. Vedi [`geometry_src/sro/README.md`](geometry_src/sro/README.md)
per la convenzione della tabella di traduzione, il modello temporale dei worker (incluso
`ft_cal_sro_min_signal_time`), la struttura binaria e la suite di test `sro`; le definizioni DAQ migrate e la
loro provenienza si trovano in [`geometry_src/sro/daq/README.md`](geometry_src/sro/daq/README.md).

<br/>

## Validazione

Per ogni rivelatore migrato, valida sia le righe del database prodotte sia il comportamento della geometria a
runtime.

Controlli consigliati:

- Confronta le righe di geometria generate con il riferimento GEMC2 in `geometry_source/<system>` nel repository
  [`gemc/clas12Tags`](https://github.com/gemc/clas12Tags).
- Conferma che nomi, volumi madre, descrizioni, posizioni, rotazioni, solidi, parametri e materiali corrispondano
  per i campi condivisi.
- Verifica che le mappature di run e variazioni si trovino nella directory del sistema.
- Usa le esportazioni PyVista per controlli rapidi dei posizionamenti prima di eseguire una simulazione Geant4 completa.
- Esegui GEMC in modalità batch e GUI quando un rivelatore dispone di geometria sufficiente da ispezionare.

Per la DC, la geometria predefinita generata dovrebbe corrispondere, token per token, a:

```text
https://github.com/gemc/clas12Tags/blob/main/geometry_source/dc/dc__geometry_default.txt
```

Comportamenti attesi per la DC:

- il run predefinito è `11`
- tutti i volumi della DC usano `g4placement_type = "passive"`
- le rotazioni ordinate sono preservate come `ordered: ...`
- la variazione obsoleta `original` non è supportata

<br/>

## CI e release

In arrivo nella prossima release: tutti i workflow basati su container compilano GEMC e i sistemi CLAS12 dai
sorgenti su immagini base Geant4 pubblicate da [`gemc/g4install`](https://github.com/gemc/g4install).
La [guida ai workflow](.github/workflows/README.md) documenta i trigger, l'autorizzazione al deployment,
i contratti tra repository, i permessi, i nuovi tentativi e le esecuzioni che è previsto vengano saltate.

Automazioni rilevanti:

| Workflow              | Scopo                                                                               |
|-----------------------|-------------------------------------------------------------------------------------|
| `deploy.yml`          | Compila GEMC e i sistemi CLAS12 nelle immagini base Geant4, poi pubblica le immagini |
| `pr-docker-image.yml` | Crea un'immagine di anteprima per ogni PR affinché i revisori possano testare il branch senza una build locale |
| `sanitize.yml`        | Esegue build dei sistemi CLAS12 con i sanitizer, senza applicarli ai sottoprogetti di terze parti |
| `codeql.yml`          | Analisi statica                                                                     |
| `doxygen.yml`         | Generazione della documentazione                                                    |
| `binary_tarballs.yml` | Ricompila GEMC ed esegue uno smoke test dopo il deployment                           |
| `dev_release.yml`     | Automazione delle release di sviluppo                                               |

Le immagini di deployment usano lo schema:

```text
ghcr.io/gemc/clas12-systems:<gemc-tag>-<os>-<version>[-<arch>]
```

Le immagini base provengono da:

```text
ghcr.io/gemc/g4install
```

Ogni pull request pubblica inoltre un'immagine di anteprima pronta all'uso per più architetture, creata dal branch
(`ghcr.io/gemc/clas12-systems:<gemc-tag>-almalinux-<version>-pr-<number>`), affinché autori e revisori possano
testarla senza una build locale — vedi [Immagine container di anteprima](CONTRIBUTING.md#preview-container-image)
nella guida ai contributi. L'immagine viene eliminata automaticamente alla chiusura della pull request.

<br/>


## Documentazione

- [Guida ai workflow CI](.github/workflows/README.md)
- [Homepage di GEMC](https://gemc.github.io/home/)
- [Repository dell'API Python](https://github.com/gemc/pygemc)
- [Repository GEMC2 / CLAS12](https://github.com/gemc/clas12Tags)
