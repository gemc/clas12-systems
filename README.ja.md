<!-- TRANSLATIONS:START (managed by bin/translate) -->
**Languages:** [EN](README.md) · [IT](README.it.md) · **日本語** · [FR](README.fr.md) · [中文](README.zh.md)
<!-- TRANSLATIONS:END -->

# CLAS12 GEMC Systems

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

CLAS12 GEMC Systems は、CLAS12 検出器ジオメトリシステムの GEMC3 実装と、各システム固有のプラグインを
収録しています。コアとなる GEMC アプリケーションおよび Python ジオメトリ API と連携する、CLAS12 用の
リポジトリです。

- [`gemc/src`](https://github.com/gemc/src) は、GEMC C++ アプリケーション、Geant4 統合、
  SQLite/ASCII/CAD/GDML ジオメトリローダー、動的プラグイン基盤、ストリーマ、同梱の `pygemc`
  環境を提供します。
- [`gemc/pygemc`](https://github.com/gemc/pygemc) は、ジオメトリと材料を定義し、GEMC データベースに
  書き込み、PyVista でジオメトリをプレビューし、VTK.js シーンをエクスポートするための Python API を
  提供します。
- [`gemc/home`](https://github.com/gemc/home) は、公開 GEMC ウェブサイト、インストールページ、チュートリアル、
  サンプル、生成されたドキュメント用アセットを収録しています。

<br/>

## 現在の対象範囲

このリポジトリでは現在、[`gemc/clas12Tags`](https://github.com/gemc/clas12Tags) からの移行作業を進めています。

| システム | ステータス                | 備考                                                |
|---------|---------------------------|-----------------------------------------------------|
| `beamline` | パッシブジオメトリ     | 次のリリースで提供予定: ネイティブメッシュと CAD メッシュ |
| `dc`    | ジオメトリとプラグイン    | ジオメトリソースとして coatjava を使用              |
| `ec`    | ジオメトリとプラグイン    | coatjava と共有の `ecal` プラグインを使用           |
| `field` | プラグイン                | cMag ライブラリによる CLAS12 磁場マップ             |
| `ft`    | ジオメトリとプラグイン    | 次のリリースで提供予定: FTCAL、FTHODO、FTTRK        |
| `ftof`  | ジオメトリとプラグイン    | ジオメトリソースとして coatjava を使用              |
| `ltcc`  | ジオメトリとプラグイン    | 光学表面を備えたネイティブおよび CAD ジオメトリ     |
| `magnets` | パッシブジオメトリ    | 次のリリースで提供予定: ソレノイドとすべての CAD ジオメトリ |
| `rich` | ジオメトリとプラグイン | 次のリリースで提供予定: 元の CAD ジオメトリと光学応答のデジタイズ |
| `pcal`  | ジオメトリと共有プラグイン | coatjava と共有の `ecal` プラグインを使用          |


<br/>

## GEMC

コアとなる GEMC リポジトリ [`gemc/src`](https://github.com/gemc/src) が実行時の動作を担います。
これには以下が含まれます。

- Geant4 のソリッド、論理ボリューム、物理配置の構築
- 動的 C++ プラグイン
- イベント生成、感応検出器、出力ストリーマ

このリポジトリは、その実行環境への CLAS12 固有の入力を管理します。

- 検出器ジオメトリ、材料定義
- CLAS12 ジオメトリを再現するために必要な run および variation のマッピング
- GEMC2 CLAS12 の参照ジオメトリおよび出力との比較検証

[`gemc/pygemc`](https://github.com/gemc/pygemc) リポジトリが Python API を定義します。

> **ゼロからビルド — GEMC の事前インストールは不要。** 次のリリースから、CLAS12 システムは、
> **GEMC が存在しない** Geant4 のみの環境（例えば `ghcr.io/gemc/g4install` イメージ）でビルドおよび
> インストールできます。インストール済みの GEMC が見つからない場合、ビルド時に `gemc` サブプロジェクトから
> GEMC を自動的にコンパイルし、同じプレフィックスにインストールします。GEMC は次の優先順位で検出されます。
> 明示的な `-Duse-gemc-location=<dir>`、インストール済みの GEMC（pkg-config または `PATH` 上の `gemc`
> バイナリ）、最後にソースからビルドするサブプロジェクトです。**Geant4 はビルドされません**。あらかじめ
> 利用可能になっている必要があり、見つからない場合は構成に失敗します。すべてのコンテナ CI ワークフローは、
> サポート対象の各ディストリビューションの g4install イメージ上で、このビルド方式を使用します。

<br/>

## ジオメトリワークフロー

各検出器システムは `geometry_src/<system>` 配下で自己完結しています。

次のリリースで提供予定: [RICH](geometry_src/rich/README.md) は、3 つの構成すべて、ネイティブ PMT と球面ミラー、
および変更を加えていない 228 個の CAD メッシュをインポートします。エアロゲルの光学特性、
H8500/H12700 エレクトロニクスプラグイン、ジオメトリ比較 CI、磁場あり/なしの HIPO 参照比較を含みます。

次のリリースで提供予定: すべての検出器は、SQLite のジオメトリ、材料、光学ミラーを `variation=default` として
格納し、run 番号で構成を選択します。各検出器の `variations.py` 内のラベルは、生成時の入力の選択と
ASCII エクスポートの命名に使用され、SQLite の variation キーではありません。この規約は CAD コンパニオン
システムにも適用されます。既存のデータベースを再生成し、ステアリングカード内の各システムの variation は
デフォルトのままにして、別の構成を選択するには `runno` を変更してください。

すべての検出器実行スクリプトは、`geometry_src/clas12_common.py` 内の共有バンククリーンアップおよび
run インデックス付けヘルパーを使用します。CAD ビルダーは `build_cad(configuration)` を通じてデータを出力し、
SQLite と ASCII の両方の出力に指定された構成を使用します。LTCC の CAD コンパニオンは、他の SQLite CAD
インポートと同様に、`factory: sqlite` を使用するようになりました。

次のリリースで提供予定: [magnets](geometry_src/magnets/README.md) は、ネイティブソレノイドと、
20 個の STL ファイルによる 39 個の CAD 配置を提供し、パッシブ配置と 3 つの GEMC2 run 構成を使用します。
region-1 DC の 6 枚の背面膜と 6 個の支持部材は、
現在は [DC](geometry_src/dc/README.md) に属し、各グループで 1 個の STL と 5 個のパッシブコピーを使用します。
重複する
`DSShield*` および `apex` シールドは beamline システムが提供します。上流側と下流側のプレートおよび
真空ジャケットは、締結部品用の穴を埋めた個別の最適化メッシュとして、元の名前を保持しています。

次のリリースで提供予定: beamline のインポートでは、ネイティブ GEMC2 ジオメトリを保持し、
横方向磁石の 3 つの選択肢を含む 49 個の STL ファイルを提供します。21 個の beamline アセットでは
三角形数が削減され、ハブとアダプターは
`Apex_Shield_Hub` および `Beamline_Adapter_1` に改名されています。残りの 28 個のメッシュはバイト単位で
元のデータを保持しています。これには、もともと粗いメッシュの出口シールドの鉛充填部も含まれ、
ケーシングとの狭い隙間が維持されています。3 個の FT アジャスターメッシュは、参照ジオメトリの
和集合体積に一致する、簡略化された 1 個の `ft_adjuster` に置き換えられています。
9 本の内側シールドボルトには `FTInnerShieldAndFlange_Bolt1` から `Bolt9` までの名前を使用し、
軸部を滑らかに、頭部を簡略化しています。銅の体積を維持し、シールドとの隙間を確保しています。
内側シールドとフランジのアセンブリは `FTInnerShieldAndFlange` に改名され、内部の空洞は保持されています。
外側フランジは `FTOuterFlange` に改名され、12 個のボルト穴を埋めて簡略化されています。
外側マウントは `FTOuterMount` に改名され、修復されるとともに、外側フランジとの干渉を避ける逃げ加工が施されています。
下流側の FT 内側シールドは `FTInnerShield` に改名され、ボルト穴を塞ぎ、
両方のフランジ面を滑らかにし、長手方向の溝は保持しています。
Moller コーンは `moller_cone` に改名され、表面の穴を埋め、下流側の FT 内側シールドとの干渉を避けるため
開口部を拡大しています。感応検出器用のデジタイズプラグインはありません。
詳細については、[beamline の注記](geometry_src/beamline/README.md)を参照してください。
variation、ステアリングカード、
メッシュ品質チェック、一次粒子を一致させたベンチマーク、および未加工メッシュに関する残存警告を説明しています。

典型的なシステムディレクトリには以下が含まれます。

| ファイル                                     | 役割                                                                                 |
|----------------------------------------------|--------------------------------------------------------------------------------------|
| `<system>.py`                                | 実行可能なメインスクリプト。`autogeometry()` を作成し、材料とボリュームを出力する    |
| `geometry.py`                                | ジオメトリ構築コード                                                                 |
| `materials.py`                               | システムの材料定義                                                                   |
| `variations.py`                              | 必要に応じて用意する run および variation のマッピング                               |
| `<system>.yaml`                              | ローカルで手軽に実行するための GEMC ステアリングカード                               |
| `../coatjava_factories/CoatjavaFactory.java` | Java ジオメトリサービスを使用する場合に必要に応じて用意する coatjava ブリッジ       |
| `plugin/meson.build`                         | デジタイズやその他の実行時拡張のための、任意の C++ プラグイン登録                    |

メインスクリプトは実行可能で、そのディレクトリから直接実行できるようにする必要があります。

```shell
cd geometry_src/dc
./dc.py 
```

システムを目視で確認できる段階になったら、`pygemc` の PyVista オプションを使用してください。

```shell
./dc.py -pvb
```

ローカルのステアリングカードで GEMC を実行します。

```shell
gemc dc.yaml
gemc dc.yaml -gui
```

感応ボリュームのジオメトリ行は、ボリュームの `digitization` フィールドで実行時プラグインを選択します。
YAML の `gsystem` エントリに指定できる `digitization` キーの用途は、これより限定的です。
`ec` と `pcal` システムが `ecal.gplugin` を共有する場合のように、システム名と異なる名前のどのプラグインを
オプション解析前に調べるべきかを GEMC に指示します。FT には 3 つの感応名（`ft_cal`、`ft_hodo`、
`ft_trk`）があるため、YAML には単純な `name: ft` エントリを記述します。オプション専用の `ft.gplugin` が
ブートストラップ時の検査で 3 つのドメインすべてを登録し、その後のジオメトリ読み込み時に、
感応ボリュームの行から 3 つのデジタイザを検出して読み込みます。

<br/>

## 参照データとの比較

生成された GEMC3 ASCII データベース（ジオメトリと材料）を、対応する
[`gemc/clas12Tags`](https://github.com/gemc/clas12Tags) の参照ファイルと比較するには、
`scripts/compare_ascii_databases.py` を使用してください。

```shell
scripts/compare_ascii_databases.py dc
```

システム引数を指定しない場合、スクリプトはローカルのすべての `geometry_src/<system>/<system>.py` 実装を
チェックします。GEMC2 と GEMC3 の ASCII 列を、名前、親ボリューム、位置、回転、ソリッド、
寸法、材料、デジタイズ（GEMC2 の `sensitivity`）、識別子（GEMC2 の `identifiers` を標準的な
`name=value` 形式に展開）という共通のジオメトリフィールドに対応付け、ボリューム名ごとにこれらの値のみを
比較します。そのため、書式や列順が異なっていても、ジオメトリが実際に一致していることを確認できます。
独自の材料を定義するシステムでは、材料についても材料名ごとに同じ方法で比較します
（密度、成分、光学特性、シンチレーション特性）。数値表記と GEMC2/GEMC3 のポリコーン配列の順序は、
比較前に正規化されます。

いずれかのフィールドが異なる場合、スクリプトはフィールド単位の不一致を出力し、ステータス `1` で終了します。
すべて一致した場合は、ステータス `0` で終了します。

<br/>

## 配置と回転

GEMC3 は、`GVolume.g4placement_type` を通じて両方の Geant4 配置規約をサポートします。

| 値        | 意味                                                                                   |
|-----------|----------------------------------------------------------------------------------------|
| `active`  | デフォルトの GEMC3 動作。`G4Transform3D(rotation, translation)` を使用                 |
| `passive` | GEMC2/clas12Tags 互換の動作。`G4PVPlacement(rotation, translation, ...)` を使用        |

GEMC2 から移植された CLAS12 検出器ボリュームは、パッシブ配置規約を使用する必要があります。

```python
gvolume.g4placement_type = "passive"
```

順序付き回転は、データベース内でも順序付きのまま保持してください。例えば、以下をフラット化してはいけません。

```text
ordered: yxz, 0*deg, 0*deg, 6*deg
```

GEMC は順序付き回転を指定された順序で適用します。これは DC で必須であり、`clas12Tags` から移植された
他の CLAS12 システムでも重要になると予想されます。

<br/>

## Coatjava

一部の CLAS12 システムは coatjava を使用し、再構成で使用するものと同じ Java ジオメトリサービスに
シミュレーションジオメトリを合わせています。このリポジトリでは coatjava を `geometry_src` 内に配置します。

```shell
./geometry_src/install_coatjava.sh -l
```

`geometry_src/coatjava` が存在しない場合、Meson の構成時に coatjava を自動的にインストールします。
CI および Docker イメージには、あらかじめ以下の必須ツールを用意する必要があります。

- Java
- Maven
- git-lfs
- jq

ヘルパースクリプトは以下のとおりです。

| パス                               | 目的                                                              |
|------------------------------------|-------------------------------------------------------------------|
| `geometry_src/install_coatjava.sh` | ローカルの coatjava コピーをインストールする                      |
| `ci/install_coatjava_deps.sh`      | サポート対象の CI イメージに Java、Maven、git-lfs、jq をインストールする |
| `ci/setup_coatjava.sh`             | 必須ツールをインストールし、必要に応じて coatjava をインストールする CI ヘルパー |

リセットフラグが明示的に指定されない限り、既存の coatjava インストールを削除しないでください。

次のリリースで提供予定: 構成時に、インストール済みの `lib/clas/coat-libs*.jar` が存在することを検証します。
ビルド失敗によって残されたソースチェックアウトは、インストール済みではなく不完全な状態として報告されます。
`-r` で再試行する前に、`build_coatjava.log` でビルド失敗の原因を調べてください。トップレベルに JAR の
コピーが存在しない場合でも、macOS Bash 3.2 でリセットできます。Maven の TLS 証明書エラーを解決するには、
正常に機能する Java トラストストアが必要です。チェックアウトをリセットしても解決しません。

次のリリースで提供予定: macOS 上で Maven が JDK 23 以降を使用する場合、インストーラは Maven の HTTPS 接続に
システムのルート証明書キーチェーンを使用します。これにより、必要な CA が macOS では信頼されているものの、
JDK 付属の CA ストアには存在しない場合に発生する JLab の証明書チェーンエラーを解決します。TLS 検証は引き続き
有効です。`MAVEN_OPTS`、`JAVA_TOOL_OPTIONS`、`JDK_JAVA_OPTIONS`、またはチェックアウト内の
`.mvn/jvm.config` にある明示的なトラストストア設定が優先されます。古い JDK や他のオペレーティングシステムでは、
従来のデフォルト設定を維持します。
Oracle の
[Apple セキュリティプロバイダ][coatjava-apple-ca] および [JSSE トラストストア設定][coatjava-jsse-ca]を参照してください。

[coatjava-apple-ca]:
  https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html
[coatjava-jsse-ca]:
  https://docs.oracle.com/en/java/javase/25/security/java-secure-socket-extension-jsse-reference-guide.html

<br/>

## ビルドとテスト

このリポジトリは Meson でビルドし、`meson/` 配下で構成された GEMC および Geant4 の依存関係を使用します。

事前に用意する必要があるのは **Geant4** だけです（モジュールをロードするか、`geant4-config` を `PATH` に
通してください）。GEMC の事前インストールは**不要**です。見つからない場合は、`gemc` サブプロジェクトから
コンパイルし、同じ `--prefix` にインストールします。これにより、Geant4 のみの環境に CLAS12 システムを
ゼロからインストールできます（[GEMC](#gemc) セクションの注記を参照）。

次のリリースで提供予定: pygemc サブプロジェクトは、GEMC がインストール済みの場合もサブプロジェクトとして
ビルドされる場合も、両方の Python 環境を管理し、`meson install` 時にそれらの依存関係をインストールします。
Python 3.10-3.14 をサポートし、`pymeshlab` は引き続き必須です。

構成、ビルド、テストを行います。

```shell
meson setup build --prefix="$PWD/install"
meson compile -C build
meson install -C build
meson test -C build --suite clas12 --print-errorlogs
```

**CLAS12 テストと GEMC コアテスト。** このリポジトリ独自のテストはすべて `clas12` スイートに属します
（ジオメトリ生成、GEMC での検出器構築、CCDB 接続、SRO チェック）。そのため、上記のコマンドと
CI（`ci/build.sh`）では `--suite clas12` を実行します。GEMC の**コア**テストは `gemc/src` に属し、
このリポジトリには含まれません。ここで GEMC を `gemc` サブプロジェクトとしてコンパイルする場合、
GEMC 自身のテストは**一切**登録されません。これらは未インストールのビルドツリー内の GEMC をテストするもので、
`gemc/src` 自身の CI が担当します。したがって、ここで単に `meson test -C build` を実行すると、
`clas12` スイートのみが実行されます。GEMC コアスイートの正式な実行場所は
[`gemc/src`](https://github.com/gemc/src) リポジトリそのものです。（`-Dinclude-subproject-tests=true`
オプションの対象は、同梱の他のサブプロジェクトである CCDB、HIPO、clas12-cmag であり、GEMC は対象外です。）

次のリリースで提供予定: 各検出器には、`clas12` および `gemc` スイートに属する `gemc_<system>` スモークテストが
あります。ジオメトリ生成後、隔離された一時ディレクトリ内でインストール済みの GEMC を起動し、
イベント数ゼロ、磁場なしで、ネイティブおよび CAD ジオメトリを構築して検出器プラグインを読み込みます。
ジオメトリテストで `build/clas12.db` にデータを格納した後は、
`meson test -C build --suite gemc --print-errorlogs` で構築のみを再実行できます。
GEMC をサブプロジェクトとしてビルドする場合は、実行ファイルに必要な実行時ディレクトリ構成が整うよう、
テスト前にインストールしてください。

GEMC をビルドする代わりに既存の GEMC インストールを再利用するには、`-Duse-gemc-location=<dir>` を指定します
（またはその `gemc` バイナリを `PATH` に通します）。

`subprojects/gemc` がローカルソースチェックアウトへのシンボリックリンクであっても、インストール済みの GEMC が
優先されます。この構成では、CLAS12 を再ビルドしてもコアは再ビルドされません。コアの変更を反映するには、
まずコアを管理する GEMC リポジトリでビルドとインストールを行い、その後 CLAS12 を再ビルドしてください。
隣接する `../src` チェックアウトの場合は次のようにします。

```shell
meson compile -C ../src/build
meson install -C ../src/build
```

既存のライブラリインストールと磁場マップを再利用するには、以下の独立したオプションを使用してください。
3 つのライブラリオプションと、設定に基づく磁場プラグインのデフォルト動作は、次のリリースで提供予定です。

| Meson オプション | 指定するパス |
| --- | --- |
| `-Duse-gemc-location=<dir>` | GEMC のインストールプレフィックス |
| `-Duse-ccdb-location=<dir>` | CCDB のインストールプレフィックス |
| `-Duse-hipo-location=<dir>` | HIPO のインストールプレフィックス |
| `-Duse-clas12-cmag-location=<dir>` | clas12-cmag のインストールプレフィックス |
| `-Duse-fields-location=<dir>` | CLAS12 磁場マップを含むディレクトリ |

例えば、4 つすべてを再利用するには次のようにします。

```shell
meson setup build --prefix="$PWD/install" \
  -Duse-ccdb-location=/absolute/path/to/ccdb \
  -Duse-hipo-location=/absolute/path/to/hipo \
  -Duse-clas12-cmag-location=/absolute/path/to/clas12-cmag \
  -Duse-fields-location=/absolute/path/to/magfield
```

各オプションのデフォルトは空で、個別に設定できます。ライブラリオプションが空の場合は、既存の依存関係設定を
維持します。ライブラリパスは絶対パスで指定する必要があり、対応するサブプロジェクトはスキップされます。
無効なインストールを指定すると構成に失敗します。ヘッダーは `include/` 配下
（古い clas12-cmag インストールでは `includes/` も可）、ライブラリは `lib/` または `lib64/` 配下に
配置されている必要があります。Meson の `-Dprefer_static=true` は、両方の種類がインストールされている場合に
静的ライブラリを優先します。プラグインで使用する静的ライブラリは、位置独立コードでビルドする必要があります。
インストール済みの CCDB を使用するには、MySQL/MariaDB クライアント開発ツールと SQLite が必要です。
インストール済みの HIPO を使用するには、LZ4 と fmt の開発パッケージが必要です。
外部のインストールは `meson install` によってコピーされません。

`-Duse-fields-location=<dir>` を指定すると、マップの取得やインストールは行わず、磁場プラグインはデフォルトで
そのディレクトリを使用します。磁場の `dir` パラメータを明示的に指定した場合は、そちらが優先されます。
オプションが空の場合、マップは `magfield` git-lfs サブプロジェクトから取得され、
`<prefix>/fields` 配下にインストールされます。プラグインは自身のインストール場所を基準とする相対位置で
そのディレクトリを見つけます。マップの取得には git-lfs が必要です。

GEMC 自体も同様の方法で検出されます。`-Duse-gemc-location=<dir>` は、指定した絶対パスのプレフィックスに
インストールされた GEMC を使用します（`lib/pkgconfig/gemc.pc` が必要です）。オプションが空の場合は、
pkg-config または `PATH` 上の `gemc` バイナリで見つかったインストール済みの GEMC を使用します。
見つからなければ、`gemc` サブプロジェクトをソースからビルドします。Geant4 はビルドされません。
あらかじめ利用可能になっている必要があり（構成前に Geant4 モジュールをロードしてください）、
見つからない場合は構成に失敗します。

次のリリースで提供予定: 同梱の CCDB は、`ccdb_system_sqlite.patch` によりシステムの SQLite を使用し、
独自に同梱する SQLite アマルガメーションを使用しなくなります。既存の未パッチの CCDB サブプロジェクトの
チェックアウトは、再ビルド前に更新する必要があります。

```shell
meson subprojects purge --confirm ccdb
```

その後、クリーンなビルドディレクトリで構成し、Meson が CCDB を取得して wrap パッチを適用するようにします。

ジオメトリテストは、登録された各 Python システムを実行し、統合された SQLite データベースを書き込みます。

```shell
meson test -C build geometry_dc --print-errorlogs
sqlite3 build/clas12.db "select system, variation, run, count(*) from geometry group by 1,2,3;"
```

CLAS12 システムレジストリは現在 `meson.build` にあります。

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

検出器名をこのリストに追加するのは、`geometry_src/<system>/<system>.py` が有効な GEMC ジオメトリを
生成できるようになってからにしてください。

<br/>

## CCDB 較正定数

検出器のデジタイズプラグイン（`dc`、`ecal`、`ft_cal`、`ft_hodo`、`ftof`、`ltcc`）は、
較正定数を CCDB から読み込みます。デフォルトでは、JLab のデータベース
`mysql://clas12reader@clasdb.jlab.org/clas12` に接続します。
別のサーバーまたはローカルの SQLite スナップショット（`sqlite:///path/to/ccdb.sqlite`）を使用するには、
`CCDB_CONNECTION` 環境変数を設定してください。これは CCDB データベースであり、
GEMC2 の `clas12.sqlite` 検出器データベースではありません。後者を指定すると、定数が空になります。
CCDB で何らかの障害（ホストに到達できない、データベースが違う、テーブルが空など）が発生した場合、
プラグインは空のデジタイズ出力を黙って生成するのではなく、明確なエラーを出して実行を中止するようになりました。

### MariaDB と MySQL のコネクタ比較（macOS）

macOS では CCDB クライアントライブラリに注意が必要です。`clas12reader` アカウントは
`mysql_native_password` で認証しますが、この認証方式は Oracle が MySQL クライアントライブラリの
バージョン 9.0 で**削除しました**（SHA1 ベースで、セキュリティ上の理由から非推奨となっていました）。
そのため、MySQL 9.x にリンクした CCDB は clasdb で認証できず、接続時に失敗します。
これは CCDB のバグではなくクライアントライブラリの制限であり、ライブラリのコンパイル時に除外された機能を
CCDB のソース変更で復元することはできません。この認証方式を引き続き提供するコネクタをインストールしてください。

```shell
brew install mariadb-connector-c   # preferred: maintained; supports native_password and caching_sha2_password
# or
brew install mysql-client@8.4      # Oracle LTS that still ships native_password
```

Meson ビルドは CCDB コネクタを自動的に選択します（`meson/meson.build`）。
優先順位は `mariadb-connector-c`、`mysql-client@8.4`、`mysql-client`、`mysql` の順です。
そのため、クリーンビルドでは手動で再リンクすることなく、動作するクライアントにリンクします。
MySQL 9.x のみがインストールされている場合でも CCDB はビルドできますが、
互換コネクタをインストールするか、サーバーアカウントを `caching_sha2_password` に移行するまで、
clasdb への接続は明確なエラーで失敗します。

これとは別に、MariaDB 固有の注意点があります。`mariadb-connector-c` は**デフォルトで TLS を必須にします**が、
clasdb は SSL なしで動作するため、そのまま MariaDB を使用してビルドすると
`Error 2026 (SSL is required, but the
server does not support it)` で失敗します。`ccdb` サブプロジェクトには、
MariaDB に対してビルドする場合に TLS の強制を無効にするパッチが適用されます
（`subprojects/ccdb.wrap` の `diff_files` → `subprojects/packagefiles/ccdb_ssl_no_enforce.patch`）。
これにより、Oracle libmysqlclient の平文接続へのフォールバックというデフォルト動作に合わせています。
このパッチは `#ifdef LIBMARIADB` で保護されているため、MySQL/Oracle クライアントには影響しません
（これらは該当オプションを削除しており、もともと TLS を必須にしていません）。
このパッチにより `mariadb-connector-c` は clasdb に接続できるため、推奨コネクタとなっています。

<br/>

## プラグインパス

CLAS12 システムのプラグインは、`<prefix>/lib/` 配下に `.gplugin` 共有ライブラリとしてインストールされます。
GEMC は、`GEMC_PLUGIN_PATH`、自身の `lib/` および `build/` ディレクトリ、OS の動的ライブラリ検索パス
（Linux では `LD_LIBRARY_PATH`、macOS では `DYLD_LIBRARY_PATH`）の順にプラグインを検索します。

最も簡単な設定は、CLAS12 システムを GEMC 自身のプレフィックスにインストールすることです。
`.gplugin` ライブラリが GEMC の検索対象である `lib/` ディレクトリに配置されるため、実行時の変数設定は不要です。
GEMC のプレフィックスは `bin/` ディレクトリの 1 階層上なので、`command -v gemc` から求められます。

```shell
meson setup build --prefix="$(dirname "$(dirname "$(command -v gemc)")")"
meson install -C build
gemc dc.yaml
```

GEMC が `PATH` 上にある一方で、異なるプレフィックスが設定されている場合、Meson は構成時に警告を出します。
その場合は、`gemc` の実行前に `GEMC_PLUGIN_PATH` を CLAS12 システムのライブラリディレクトリに設定してください。

```shell
export GEMC_PLUGIN_PATH=$(pkg-config --variable=plugindir clas12-systems)
gemc dc.yaml
```

または、コマンドラインで指定します。

```shell
gemc dc.yaml -plugin_path=/path/to/clas12-systems/lib
```

プラグインが見つからない場合、GEMC はパスの問題を診断しやすいように、エラーとともに
`GEMC_PLUGIN_PATH` の現在の値を出力します。

Meson ビルドのインストール先プレフィックスでは、pkg-config ファイルを通じてプラグインディレクトリを取得できます。

```shell
# After: meson install -C build --prefix=/my/clas12/prefix
export PKG_CONFIG_PATH=/my/clas12/prefix/lib/pkgconfig:$PKG_CONFIG_PATH
export GEMC_PLUGIN_PATH=$(pkg-config --variable=plugindir clas12-systems)
```

<br/>


## プラグインビルドモデル

システムプラグインはレジストリパターンを使用します。

1. 検出器固有の `geometry_src/<system>/plugin/meson.build` が `clas12_plugins` に辞書を追加します。
2. トップレベルの `meson.build` だけが、それらのエントリからインストール対象の共有ライブラリを生成します。
3. インストールする GEMC プラグインには `.gplugin` サフィックスを使用する必要があります。

これにより、CLAS12 システム全体でプラグインのインストール方法を統一し、
検出器ごとに独自のビルドロジックを用意せずに済みます。

### ロギングテンプレート

次のリリースで提供予定: プラグインのロギングには、メッセージ全体を渡す `GLogger` API を使用します。
英語の文を分割せず、値は番号付きプレースホルダを通じて渡してください。

```cpp
log->info(1, "Loaded %1 constants for run %2.", count, runno);
```

`debug`、`warning`、`error`、`critical` も同じプレースホルダ規則に従います。
対応する GEMC ヘッダーを使用してプラグインを再ビルドしてください。従来の文字列連結形式の呼び出しは
移行が必要です。動的な診断テキストは `log->warning("%1", text)` で値として渡すと、
テキスト内のパーセント記号がそのまま保持されます。

生成された英語カタログは `translations/en.yaml` にあります。`translations/catalog.yaml` で
対象のプラグインソースを選択します。隣接する GEMC ソースツリーの共有抽出ツールを使用して、再生成または検査します。

```shell
../src/build/subprojects/pygemc/python_env/bin/python ../src/ci/extract_messages.py extract --root .
../src/build/subprojects/pygemc/python_env/bin/python ../src/ci/extract_messages.py extract --root . --check
../src/build/subprojects/pygemc/python_env/bin/python ../src/ci/extract_messages.py validate-tree --root .
```

英語メッセージは、生成されたカタログではなく C++ 内で編集してください。翻訳の検証については
[カタログガイド](https://github.com/gemc/src/blob/main/translations/README.md)を参照してください。
実行時のロギングでは言語を自動的に選択します。`-language=it` でイタリア語を選択し、
`-language=en` で英語を強制します。翻訳がないメッセージには英語のテキストを使用します。
Meson はプラグインカタログを `<prefix>/share/gemc/translations/clas12` 配下にインストールします。
他のインストールプレフィックス内のカタログも、既存のプラグイン検索パスを通じて検出できます。
対応する GEMC ヘッダーおよび新しい `glogging` ライブラリを使用してプラグインを再ビルドしてください。
共有の Claude/Codex ワークフローは、既存の平日 cron ジョブで言語カタログを生成します。
その `gemc/clas12-messages` エントリは、検証を伴う再開可能なバッチを使用し、ソースの git コミットを追跡します。
Test ワークフローも、エージェントを使用せずに生成されたすべてのカタログを検証し、必須の言語ファイル、
キー、プレースホルダ、パーセント記号のエスケープ、空白をチェックします。未翻訳メッセージについては、
英語へのフォールバックを前提に翻訳カバレッジを報告します。翻訳の正確性は引き続きエージェントレビューで確認します。

<br/>

## 磁場

CLAS12 は、解析モデルではなく、測定されたソレノイドとトーラスの磁場マップに基づく**マップ磁場**を使用します。
磁場は `plugins/field/` 配下の `gfieldclas12-cmag` プラグインが提供します。
このプラグインは、David Heddle の [cMag](https://github.com/JeffersonLab/clas12-cmag) ライブラリ
（`clas12-cmag` サブプロジェクト）を通じて CLAS12 のソレノイドとトーラスのバイナリマップを読み込み、
各ステップ点における合成磁場を返します。

磁場はコア GEMC の汎用 `gfields` ノードで設定し、`type: clas12-cmag` でこのプラグインを選択します。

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

`global_field` の値は設定した磁場名（上記の `clas12`）であり、ソレノイド/トーラスのマップ名ではありません。
マップ名とマップごとのスケール係数は `gfields` エントリに指定します。
これは、GEMC2 の `global_field: Symm_solenoid_...:Symm_torus_...` 形式および
従来のハードコードされたスケール指定先 `binary_torus` / `binary_solenoid` を、
明示的な `torus`、`solenoid`、`torus_scale`、`solenoid_scale` パラメータに置き換えるものです。

追加のスカラーキー（マップごとの変位、全体の原点/回転、`interpolation`）は、そのままプラグインに渡されます。

磁場マップは `magfield` git-lfs サブプロジェクトから取得し、`meson
install` 時に `<prefix>/fields` へコピーします（`meson/install_fields.py` を参照）。
プラグインは、自身に隣接してインストールされた `fields` ディレクトリ（`<plugin_dir>/../fields`）から
マップを読み込みます。`-Duse-fields-location=<dir>` を指定して構成すると、サブプロジェクトをスキップし、
既存のマップディレクトリを使用します（クローンもインストールも行いません）。
実行時に `FIELD` や `FIELD_DIR` 環境変数は不要です。明示的な `dir` パラメータで場所を上書きできます。

<br/>

## ストリーミングリードアウト（SRO）

**次のリリースで提供予定。** CLAS12 システムは、通常のイベント出力の代わりに、またはそれと並行して、
JLAB DAQ バイナリ形式のストリーミングリードアウト（SRO）フレームを出力できます。
GEMC が汎用の `sro` ストリーマを提供し、システムプラグインはデジタイザとともに
`GSROImplementationFactory` をエクスポートすることでペイロードを供給します。現在、SRO ペイロードを
供給するのは **FT-Cal** のみです（`ft_cal.gplugin` 経由）。他の FT デジタイザは SRO モデルを持たず、
通常の出力を継続します。

コマンドラインから SRO を有効にするには、`sro` ストリーマ形式とペイロードを提供するプラグインを選択し、
データ収集のイベント時間幅にゼロ以外の値を指定します。

```shell
gemc geometry_src/ft/ft.yaml -n=10000 \
  -gstreamer='[{format: sro, filename: ftcal_sro, implementation: ft_cal}]' \
  -eventTimeWidth='10*ns'
```

- `format: sro` は GEMC の SRO ストリーマを選択します。`implementation: ft_cal` はペイロードを生成する
  プラグインを指定します。`filename` は出力のベース名です。
- `-eventTimeWidth` は、データ収集の時間軸上で連続するイベント間の間隔を設定します。デフォルト値のゼロでは
  SRO 実行が拒否されるため、明示的に設定する必要があります（上記の `10*ns` は例であり、測定された
  CLAS12 ビームパラメータではありません）。通常の出力を行う実行では不要です。
- 出力ファイルはクレートごとに `<basename>_r<resolved_run>_crate<crate>.ev` として書き込まれます。
  同じベース名と run を再利用すると、ファイルが上書きされます。

FT のブートストラップ用登録プラグイン `ft.gplugin` が `ft_cal.gplugin` のオプションを提供するため、
追加のオプションノードは不要です。変換テーブルの規約、ワーカーのタイミングモデル
（`ft_cal_sro_min_signal_time` を含む）、バイナリレイアウト、および `sro` テストスイートについては、
[`geometry_src/sro/README.md`](geometry_src/sro/README.md) を参照してください。
移植された DAQ 定義とその出典は [`geometry_src/sro/daq/README.md`](geometry_src/sro/daq/README.md) にあります。

<br/>

## 検証

移植した各検出器について、生成されたデータベース行と実行時のジオメトリ動作の両方を検証してください。

推奨するチェック項目:

- 生成されたジオメトリ行を、[`gemc/clas12Tags`](https://github.com/gemc/clas12Tags) の
  `geometry_source/<system>` 配下にある GEMC2 参照データと比較します。
- 共通のフィールドについて、名前、親ボリューム、説明、位置、回転、ソリッド、パラメータ、材料が一致することを
  確認します。
- run および variation のマッピングがシステムディレクトリ内で完結していることを確認します。
- Geant4 を本格的に実行する前に、PyVista エクスポートで配置を手早く確認します。
- 検出器に確認可能な程度のジオメトリがそろったら、GEMC をバッチモードと GUI モードで実行します。

DC では、生成されたデフォルトジオメトリが、次の参照データとトークン単位で一致する必要があります。

```text
https://github.com/gemc/clas12Tags/blob/main/geometry_source/dc/dc__geometry_default.txt
```

DC で想定される仕様:

- デフォルトの run は `11`
- すべての DC ボリュームは `g4placement_type = "passive"` を使用する
- 順序付き回転は `ordered: ...` として保持される
- 廃止された `original` variation はサポートされない

<br/>

## CI とリリース

次のリリースで提供予定: すべてのコンテナワークフローは、
[`gemc/g4install`](https://github.com/gemc/g4install) が公開する Geant4 ベースイメージ上で、
GEMC と CLAS12 システムをソースからビルドします。[ワークフローガイド](.github/workflows/README.md)では、
トリガー、デプロイの認可、リポジトリ間の取り決め、権限、再試行、および想定どおりにスキップされる実行を説明します。

関連する自動化:

| ワークフロー          | 目的                                                                                |
|-----------------------|-------------------------------------------------------------------------------------|
| `deploy.yml`          | Geant4 ベースイメージで GEMC と CLAS12 システムをビルドし、イメージを公開する        |
| `pr-docker-image.yml` | PR ごとのプレビューイメージをビルドし、レビュアーがローカルビルドなしでブランチをテストできるようにする |
| `sanitize.yml`        | サードパーティのサブプロジェクトにはサニタイザを適用せず、CLAS12 システムのサニタイザビルドを実行する |
| `codeql.yml`          | 静的解析                                                                            |
| `doxygen.yml`         | ドキュメント生成                                                                    |
| `binary_tarballs.yml` | デプロイ後に GEMC を再ビルドし、スモークテストを実行する                             |
| `dev_release.yml`     | 開発リリースの自動化                                                                |

デプロイするイメージには、次の命名パターンを使用します。

```text
ghcr.io/gemc/clas12-systems:<gemc-tag>-<os>-<version>[-<arch>]
```

ベースイメージは次から取得します。

```text
ghcr.io/gemc/g4install
```

各プルリクエストでは、ブランチからビルドした、すぐに実行できるマルチアーキテクチャのプレビューイメージ
（`ghcr.io/gemc/clas12-systems:<gemc-tag>-almalinux-<version>-pr-<number>`）も公開します。
これにより、作成者とレビュアーはローカルビルドなしでテストできます。コントリビューションガイドの
[プレビューコンテナイメージ](CONTRIBUTING.md#preview-container-image)を参照してください。
このイメージは、プルリクエストがクローズされると自動的に削除されます。

<br/>


## ドキュメント

- [CI ワークフローガイド](.github/workflows/README.md)
- [GEMC ホームページ](https://gemc.github.io/home/)
- [Python API リポジトリ](https://github.com/gemc/pygemc)
- [GEMC2 / CLAS12 リポジトリ](https://github.com/gemc/clas12Tags)
