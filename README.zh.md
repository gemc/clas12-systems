<!-- TRANSLATIONS:START (managed by bin/translate) -->
**Languages:** [EN](README.md) · [IT](README.it.md) · [日本語](README.ja.md) · [FR](README.fr.md) · **中文**
<!-- TRANSLATIONS:END -->

# CLAS12 GEMC 探测器系统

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

CLAS12 GEMC Systems 包含 CLAS12 探测器几何系统的 GEMC3 实现及其系统专用插件。它是核心 GEMC 应用
程序和 Python 几何 API 的 CLAS12 配套仓库：

- [`gemc/src`](https://github.com/gemc/src) 提供 GEMC C++ 应用程序、Geant4 集成、
  SQLite/ASCII/CAD/GDML 几何加载器、动态插件基础设施、流输出器以及随附的 `pygemc`
  环境。
- [`gemc/pygemc`](https://github.com/gemc/pygemc) 提供 Python API，用于定义几何与材料、
  写入 GEMC 数据库、通过 PyVista 预览几何以及导出 VTK.js 场景。
- [`gemc/home`](https://github.com/gemc/home) 包含公开的 GEMC 网站、安装页面、教程、
  示例以及生成的文档资源。

<br/>

## 当前范围

本仓库正在从 [`gemc/clas12Tags`](https://github.com/gemc/clas12Tags) 迁移。

| 系统    | 状态                      | 说明                                                 |
|---------|---------------------------|-----------------------------------------------------|
| `beamline` | 非灵敏几何             | 下一版本即将推出：原生几何与 CAD 网格                 |
| `dc`    | 几何与插件                | 使用 coatjava 作为几何来源                           |
| `ec`    | 几何与插件                | 使用 coatjava 和共享的 `ecal` 插件                    |
| `field` | 插件                      | 通过 cMag 库提供基于磁场图的 CLAS12 磁场              |
| `ft`    | 几何与插件                | 下一版本即将推出：FTCAL、FTHODO 与 FTTRK              |
| `ftof`  | 几何与插件                | 使用 coatjava 作为几何来源                           |
| `ltcc`  | 几何与插件                | 带光学表面的原生几何与 CAD 几何                       |
| `magnets` | 非灵敏几何             | 下一版本即将推出：螺线管与全部 CAD 几何               |
| `rich` | 几何与插件 | 下一版本即将推出：原始 CAD 与光学数字化 |
| `pcal`  | 几何与共享插件 | 使用 coatjava 和共享的 `ecal` 插件 |


<br/>

## GEMC

核心 GEMC 仓库 [`gemc/src`](https://github.com/gemc/src) 负责运行时行为，包括：

- Geant4 实体、逻辑体和物理放置的构建
- 动态 C++ 插件
- 事件生成、灵敏探测器和流输出器

本仓库负责向该运行时提供 CLAS12 专用输入：

- 探测器几何、材料定义，
- 重现 CLAS12 几何所需的运行编号和变体映射
- 对照 GEMC2 CLAS12 参考几何与输出进行验证

[`gemc/pygemc`](https://github.com/gemc/pygemc) 仓库定义了 Python API。

> **从零构建——无需预装 GEMC。** 从即将发布的版本起，CLAS12 系统可以在纯 Geant4 环境
> （例如 `ghcr.io/gemc/g4install` 镜像）中构建和安装，**无需预先安装
> GEMC**：当找不到已安装的 GEMC 时，构建过程会自动从 `gemc`
> 子项目编译 GEMC，并将其安装到同一前缀下。GEMC 按以下顺序查找：先是显式指定的
> `-Duse-gemc-location=<dir>`，然后是已安装的 GEMC（通过 pkg-config 或 `PATH` 上的 `gemc` 二进制文件），
> 最后是从源码构建的子项目。**构建过程绝不会构建 Geant4**：它必须已经可用，否则配置
> 将失败。所有容器 CI 工作流都在各受支持发行版的 g4install 镜像上采用此方式。

<br/>

## 几何工作流

每个探测器系统均独立包含在 `geometry_src/<system>` 下。

下一版本即将推出：[RICH](geometry_src/rich/README.md) 导入全部三种配置、原生 PMT 与球面反射镜，
以及 228 个未改动的 CAD 网格。它包含气凝胶光学属性、H8500/H12700 电子学插件、几何比较 CI，以及
有磁场/无磁场的 HIPO 参考比较。

下一版本即将推出：每个探测器都在 `variation=default` 下存储 SQLite 几何、材料和光学反射镜，并
通过运行编号进行选择。每个探测器的 `variations.py` 中的标签用于选择生成输入并命名 ASCII 导出文件；
它们不是 SQLite 变体键。此约定同样适用于 CAD 配套系统。请重新生成现有数据库，将运行控制卡中
每个系统的变体保留为默认值，并通过修改 `runno` 来选择其他配置。

所有探测器运行脚本都使用 `geometry_src/clas12_common.py` 中共享的数据组清理和运行编号索引辅助函数。
CAD 构建器通过 `build_cad(configuration)` 发布数据，并对 SQLite 和 ASCII 输出使用所提供的同一配置。
LTCC 的 CAD 配套系统现在与其他 SQLite CAD 导入一样，使用 `factory: sqlite`。

下一版本即将推出：[magnets](geometry_src/magnets/README.md) 提供原生螺线管，以及由 20 个 STL 文件
生成的 39 个 CAD 放置实例，采用被动放置约定，并包含三种 GEMC2 运行配置。
第 1 区 DC 的六个背膜和六个支架现在归属于 [DC](geometry_src/dc/README.md)，每组使用一个 STL
和五个被动放置副本。重复的
`DSShield*` 和 `apex` 屏蔽由 beamline 系统提供。上游和下游板件
以及真空夹套保留其原始名称，各自作为独立的优化网格，并已填补紧固件孔。

下一版本即将推出：beamline 导入保留原生 GEMC2 几何，并提供 49 个
STL 文件，包括三种横向磁铁备选方案。21 个 beamline 资源的三角网格已精简；
轮毂和适配器被重命名为
`Apex_Shield_Hub` 和 `Beamline_Adapter_1`。其他 28 个网格的字节内容保持不变，包括
原本三角网格就较稀疏的出口屏蔽铅填充件，其与外壳之间的狭小间隙得以保留。三个 FT 调节器
网格被替换为一个简化的 `ft_adjuster`，其并集体积与参考模型一致。
九个内屏蔽螺栓使用 `FTInnerShieldAndFlange_Bolt1` 到 `Bolt9`，具有平滑的杆身
和简化的头部，使其铜材体积保持一致，并与屏蔽保持间隙。
内屏蔽与法兰组件被重命名为 `FTInnerShieldAndFlange`，其封闭内腔得以保留。
外法兰被重命名为 `FTOuterFlange`，并通过填补十二个螺栓孔进行简化。
外支座被重命名为 `FTOuterMount`，经过修复并去料避让，以免与外法兰干涉。
下游 FT 内屏蔽被重命名为 `FTInnerShield`，螺栓孔已封闭，
两个法兰面均已平整化，纵向凹槽得以保留。
Moller 锥被重命名为 `moller_cone`，表面孔已填补，开口已扩大，以免与
下游 FT 内屏蔽干涉。该系统没有灵敏探测器数字化插件。
请参阅 [beamline 说明](geometry_src/beamline/README.md)，了解
变体、运行控制卡、
网格质量检查、初级粒子条件匹配的基准测试以及尚存的原始网格警告。

一个典型的系统目录包含：

| 文件                                         | 作用                                                                                 |
|----------------------------------------------|--------------------------------------------------------------------------------------|
| `<system>.py`                                | 可执行主脚本；创建 `autogeometry()` 并发布材料和几何体                                 |
| `geometry.py`                                | 几何构建代码                                                                         |
| `materials.py`                               | 系统材料定义                                                                         |
| `variations.py`                              | 可选的运行编号与变体映射                                                             |
| `<system>.yaml`                              | 用于快速本地运行的 GEMC 运行控制卡                                                    |
| `../coatjava_factories/CoatjavaFactory.java` | 可选的 coatjava 桥接，用于采用 Java 几何服务的情况                                      |
| `plugin/meson.build`                         | 可选的 C++ 插件注册，用于数字化或其他运行时扩展                                        |

主脚本应具有可执行权限，并可直接从其所在目录运行：

```shell
cd geometry_src/dc
./dc.py 
```

当某个系统准备好进行可视化检查时，使用 `pygemc` 的 PyVista 选项：

```shell
./dc.py -pvb
```

使用本地运行控制卡运行 GEMC：

```shell
gemc dc.yaml
gemc dc.yaml -gui
```

灵敏几何体记录通过几何体的 `digitization` 字段选择其运行时插件。YAML `gsystem` 条目中可选的
`digitization` 键用途更具体：它告诉 GEMC 在解析选项之前要探测哪个与系统名称不同的插件，例如
`ec` 和 `pcal` 系统共享 `ecal.gplugin` 的情形。FT 有三个灵敏探测器名称
（`ft_cal`、`ft_hodo` 和 `ft_trk`），因此其 YAML 仅保留普通的 `name: ft` 条目。仅提供选项的
`ft.gplugin` 在引导探测期间注册全部三个域；随后，几何加载过程会从灵敏几何体记录中发现并加载
这三个数字化器。

<br/>

## 参考检查

使用 `scripts/compare_ascii_databases.py` 将生成的 GEMC3 ASCII 数据库（几何和
材料）与对应的 [`gemc/clas12Tags`](https://github.com/gemc/clas12Tags) 参考文件进行比较：

```shell
scripts/compare_ascii_databases.py dc
```

不带系统参数时，脚本会检查所有本地的 `geometry_src/<system>/<system>.py` 实现。
脚本将 GEMC2 和 GEMC3 的 ASCII 列映射到共同的几何字段——名称、母体、位置、旋转、实体、
尺寸、材料、数字化（GEMC2 的 `sensitivity`）以及标识符（GEMC2 的 `identifiers`，展开为
规范的 `name=value` 形式）——并按几何体名称仅比较这些字段值，因此格式和
列顺序的差异不会掩盖实际相符的几何。对于定义了自定义材料的系统，材料也按材料
名称以相同方式比较（密度、组分、光学与闪烁属性）。
数值表示形式以及 GEMC2/GEMC3 的多圆锥体数组顺序会在比较前进行规范化。

当任何字段存在差异时，脚本会打印字段级的差异，并以状态码 `1` 退出；全部匹配时
以状态码 `0` 退出。

<br/>

## 放置与旋转

GEMC3 通过 `GVolume.g4placement_type` 支持两种 Geant4 放置约定：

| 值        | 含义                                                                                    |
|-----------|----------------------------------------------------------------------------------------|
| `active`  | 默认的 GEMC3 行为；使用 `G4Transform3D(rotation, translation)`                           |
| `passive` | 与 GEMC2/clas12Tags 兼容的行为；使用 `G4PVPlacement(rotation, translation, ...)`         |

从 GEMC2 移植的 CLAS12 探测器几何体应使用被动放置约定：

```python
gvolume.g4placement_type = "passive"
```

在数据库中保留有序旋转及其顺序。例如，不要将以下表示展开合并：

```text
ordered: yxz, 0*deg, 0*deg, 6*deg
```

GEMC 按指定顺序应用有序旋转。这对 DC 是必需的，预计对其他从 `clas12Tags` 移植的
CLAS12 系统也会有影响。

<br/>

## Coatjava

某些 CLAS12 系统使用 coatjava，使模拟几何采用与重建相同的 Java 几何服务。
本仓库将 coatjava 保存在本地的 `geometry_src` 下：

```shell
./geometry_src/install_coatjava.sh -l
```

如果缺少 `geometry_src/coatjava`，Meson 配置过程会自动安装 coatjava。CI 和 Docker 镜像必须
先提供以下必备工具：

- Java
- Maven
- git-lfs
- jq

辅助脚本如下：

| 路径                               | 用途                                                              |
|------------------------------------|-------------------------------------------------------------------|
| `geometry_src/install_coatjava.sh` | 安装本地 coatjava 副本                                            |
| `ci/install_coatjava_deps.sh`      | 在受支持的 CI 镜像中安装 Java、Maven、git-lfs 和 jq                  |
| `ci/setup_coatjava.sh`             | CI 辅助脚本，先安装必备工具，再按需安装 coatjava                    |

除非明确要求使用重置标志，否则不要删除现有的 coatjava 安装。

下一版本即将推出：配置过程会验证已安装的 `lib/clas/coat-libs*.jar` 是否存在。
构建失败后留下的源码检出副本会被报告为不完整，而不是已安装。使用 `-r` 重试之前，
请检查 `build_coatjava.log` 中的构建失败原因。即使不存在顶层 JAR 副本，重置功能也能在 macOS Bash 3.2
中正常工作。Maven TLS 证书错误需要通过可用的 Java 信任库来解决；
重置源码检出副本无法解决这类问题。

下一版本即将推出：在 macOS 上，当 Maven 使用 JDK 23 或更新版本时，安装程序会使用系统
根证书钥匙串进行 Maven HTTPS 连接。当所需 CA 受 macOS 信任，但不在 JDK 自带的 CA 存储中时，
这可解决 JLab 证书链错误。TLS 验证仍然启用。
`MAVEN_OPTS`、`JAVA_TOOL_OPTIONS`、`JDK_JAVA_OPTIONS` 或源码检出副本的
`.mvn/jvm.config` 中显式指定的信任库设置具有更高优先级；较旧的 JDK 和其他操作系统保留默认设置。
请参阅 Oracle 的
[Apple 安全提供程序][coatjava-apple-ca] 和 [JSSE 信任库设置][coatjava-jsse-ca]。

[coatjava-apple-ca]:
  https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html
[coatjava-jsse-ca]:
  https://docs.oracle.com/en/java/javase/25/security/java-secure-socket-extension-jsse-reference-guide.html

<br/>

## 构建与测试

本仓库使用 Meson 构建，并使用在 `meson/` 下配置的 GEMC 和 Geant4 依赖。

只有 **Geant4** 必须事先可用（加载其模块 / 确保 `geant4-config` 位于 `PATH` 上）。GEMC **不需要**
预装：如果找不到它，就从 `gemc` 子项目编译并安装到相同的
`--prefix`。因此，CLAS12 系统可以在纯 Geant4 环境中从零安装（见
[GEMC](#gemc) 一节中的提示框）。

下一版本即将推出：pygemc 子项目管理两个 Python 环境，并在 `meson install` 期间安装
其依赖，无论 GEMC 已经安装还是作为子项目构建。
支持 Python 3.10-3.14，且仍需要 `pymeshlab`。

配置、构建和测试：

```shell
meson setup build --prefix="$PWD/install"
meson compile -C build
meson install -C build
meson test -C build --suite clas12 --print-errorlogs
```

**CLAS12 测试与 GEMC 核心测试。** 本仓库自身的测试全部属于 `clas12` 套件（几何
生成、GEMC 中的探测器构建、CCDB 连通性以及 SRO 检查），因此上述命令
和 CI（`ci/build.sh`）都运行 `--suite clas12`。GEMC **核心**测试属于 `gemc/src`，不属于
本仓库：当 GEMC 在此处作为 `gemc` 子项目编译时，它不会注册**任何**自身测试——
这些测试针对构建树中尚未安装的 GEMC，由 `gemc/src` 自身的 CI 负责。因此，此处直接执行
`meson test -C build` 只会运行 `clas12` 套件；运行 GEMC 核心套件的正式位置
是 [`gemc/src`](https://github.com/gemc/src) 仓库本身。（`-Dinclude-subproject-tests=true`
选项控制的是其他随附子项目——CCDB、HIPO、clas12-cmag——不包括 GEMC。）

下一版本即将推出：每个探测器在 `clas12` 和 `gemc` 套件中都有一个 `gemc_<system>` 冒烟测试。
几何生成后，该测试会在隔离的临时目录中启动已安装的 GEMC，构建原生几何和 CAD 几何，
并在零事件、无磁场的条件下加载探测器插件。
几何测试填充 `build/clas12.db` 后，可使用
`meson test -C build --suite gemc --print-errorlogs` 仅重新运行几何构建检查。当 GEMC 作为子项目构建时，
请在测试前安装它，使可执行文件具备所需的运行时目录布局。

要复用现有的 GEMC 安装而不重新构建，可传入 `-Duse-gemc-location=<dir>`（或将其 `gemc`
二进制文件放到 `PATH` 上）。

即使 `subprojects/gemc` 是指向本地源码检出副本的符号链接，已安装的 GEMC 仍优先使用。
在这种配置下，重新构建 CLAS12 不会重新构建核心。要包含核心的更改，请先构建并
安装维护核心代码的 GEMC 仓库，再重新构建 CLAS12。对于同级的 `../src` 检出副本：

```shell
meson compile -C ../src/build
meson install -C ../src/build
```

使用以下相互独立的选项来复用现有的库安装和磁场图。三个库复用
选项以及磁场插件默认目录的配置功能将在下一版本推出。

| Meson 选项 | 需提供的路径 |
| --- | --- |
| `-Duse-gemc-location=<dir>` | GEMC 安装前缀 |
| `-Duse-ccdb-location=<dir>` | CCDB 安装前缀 |
| `-Duse-hipo-location=<dir>` | HIPO 安装前缀 |
| `-Duse-clas12-cmag-location=<dir>` | clas12-cmag 安装前缀 |
| `-Duse-fields-location=<dir>` | 包含 CLAS12 磁场图的目录 |

例如，要同时复用三个库安装和磁场图：

```shell
meson setup build --prefix="$PWD/install" \
  -Duse-ccdb-location=/absolute/path/to/ccdb \
  -Duse-hipo-location=/absolute/path/to/hipo \
  -Duse-clas12-cmag-location=/absolute/path/to/clas12-cmag \
  -Duse-fields-location=/absolute/path/to/magfield
```

每个选项默认为空，且可独立设置。库选项为空时，会保留现有的
依赖设置。提供的库路径必须是绝对路径，并会跳过对应子项目；无效的安装
会导致配置失败。头文件应位于 `include/` 下（较旧的 clas12-cmag 安装也支持 `includes/`），
库应位于 `lib/` 或 `lib64/` 下。两种库都已安装时，Meson 的 `-Dprefer_static=true` 会优先选择
静态库；插件使用的静态库必须采用位置无关代码构建。已安装的 CCDB
需要 MySQL/MariaDB 客户端开发工具和 SQLite；已安装的 HIPO 需要 LZ4 和 fmt 开发包。
`meson install` 不会复制外部安装的内容。

使用 `-Duse-fields-location=<dir>` 时，不会获取或安装任何磁场图，磁场插件默认使用该目录。
显式指定的磁场 `dir` 参数仍具有更高优先级。该选项为空时，磁场图来自
`magfield` git-lfs 子项目，并安装到 `<prefix>/fields` 下；插件根据自身安装位置
定位该目录。获取磁场图需要 git-lfs。

GEMC 本身也采用相同的查找方式。`-Duse-gemc-location=<dir>` 使用安装在该绝对
前缀下的 GEMC（要求存在 `lib/pkgconfig/gemc.pc`）。该选项为空时，如果通过 pkg-config
或 `PATH` 上的 `gemc` 二进制文件找到已安装的 GEMC，就使用它；否则从源码构建 `gemc` 子项目。
构建过程绝不会构建 Geant4：它必须已经可用（配置前加载 Geant4 模块），
缺失时配置会失败。

下一版本即将推出：随附的 CCDB 通过 `ccdb_system_sqlite.patch` 使用系统 SQLite，避免使用其
私有的 SQLite 合并源码。现有未打补丁的 CCDB 子项目检出副本必须在重新构建前刷新：

```shell
meson subprojects purge --confirm ccdb
```

然后配置一个全新的构建目录，使 Meson 获取 CCDB 并应用 wrap 补丁。

几何测试会运行每个已注册的 Python 系统，并写入合并后的 SQLite 数据库：

```shell
meson test -C build geometry_dc --print-errorlogs
sqlite3 build/clas12.db "select system, variation, run, count(*) from geometry group by 1,2,3;"
```

CLAS12 系统注册表目前位于 `meson.build` 中：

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

只有当 `geometry_src/<system>/<system>.py` 已能生成有效的 GEMC
几何时，才将探测器名称加入此列表。

<br/>

## CCDB 标定常数

探测器数字化插件（`dc`、`ecal`、`ft_cal`、`ft_hodo`、`ftof`、`ltcc`）从 CCDB 加载其标定
常数。默认情况下，它们连接到 JLab 数据库
`mysql://clas12reader@clasdb.jlab.org/clas12`；可设置
`CCDB_CONNECTION` 环境变量，将其指向其他服务器或本地 SQLite 快照
（`sqlite:///path/to/ccdb.sqlite`）。注意，这是 CCDB 数据库，而非 GEMC2 的 `clas12.sqlite` 探测器
数据库——指向后者会得到空的常数集。发生任何 CCDB 故障（主机不可达、数据库选错、
表为空）时，插件现在都会给出清晰的错误并中止运行，而不是静默地产生空的数字化
输出。

### MariaDB 与 MySQL 连接器（macOS）

在 macOS 上使用 CCDB 客户端库需要留意。`clas12reader` 账户使用
`mysql_native_password` 认证，Oracle 已在 MySQL 客户端库 9.0 版本中**移除**该方案
（它基于 SHA1，因安全原因已被弃用）。因此，链接到 MySQL 9.x 的 CCDB 无法向
clasdb 进行身份认证，并会在连接时失败——这是客户端库的限制，不是 CCDB 的缺陷；修改 CCDB
源码无法恢复编译时已从库中移除的功能。请安装仍提供该功能的连接器：

```shell
brew install mariadb-connector-c   # preferred: maintained; supports native_password and caching_sha2_password
# or
brew install mysql-client@8.4      # Oracle LTS that still ships native_password
```

Meson 构建会自动选择 CCDB 连接器（`meson/meson.build`），优先顺序依次为
`mariadb-connector-c`、`mysql-client@8.4`、`mysql-client` 和 `mysql`，因此全新构建会自动链接可用的
客户端，无需手动重新链接。如果只安装了 MySQL 9.x，CCDB 仍能构建，但连接到 clasdb 时会失败并给出
清晰的错误，直到安装兼容的连接器（或服务器账户迁移到
`caching_sha2_password`）。

另一个独立的问题与 MariaDB 特有的行为有关：`mariadb-connector-c` **默认强制使用 TLS**，
而 clasdb 未启用 SSL，因此按默认配置构建的 MariaDB 客户端会连接失败，报错为 `Error 2026 (SSL is required, but the
server does not support it)`。`ccdb` 子项目已打补丁（通过 `subprojects/ccdb.wrap` 的 `diff_files` →
`subprojects/packagefiles/ccdb_ssl_no_enforce.patch`），在针对 MariaDB 构建时禁用 TLS 强制要求，
与 Oracle libmysqlclient 默认允许回退到明文连接的行为保持一致。该补丁受 `#ifdef LIBMARIADB` 保护，因此
对 MySQL/Oracle 客户端不起作用（这些客户端已移除该选项，本身也不强制使用 TLS）。应用补丁后，
`mariadb-connector-c` 就能连接到 clasdb，因此它是推荐的连接器。

<br/>

## 插件路径

CLAS12 系统插件以 `.gplugin` 共享库的形式安装在 `<prefix>/lib/` 下。GEMC 按以下顺序
搜索插件：`GEMC_PLUGIN_PATH`、自身的 `lib/` 和 `build/` 目录，然后是操作系统的
动态库搜索路径（Linux 上为 `LD_LIBRARY_PATH`，macOS 上为 `DYLD_LIBRARY_PATH`）。

最简单的设置是将 CLAS12 系统安装到 GEMC 自身的前缀下，这样 `.gplugin` 库就会安装到
GEMC 已搜索的 `lib/` 目录中，无需设置运行时变量。GEMC 的前缀位于其 `bin/`
目录的上一级，因此可根据 `command -v gemc` 的结果推导出来：

```shell
meson setup build --prefix="$(dirname "$(dirname "$(command -v gemc)")")"
meson install -C build
gemc dc.yaml
```

如果 GEMC 位于 `PATH` 上，但配置了不同的前缀，Meson 会在配置时打印警告。在这种
情况下，运行 `gemc` 前请将 `GEMC_PLUGIN_PATH` 设置为 CLAS12 系统的库目录：

```shell
export GEMC_PLUGIN_PATH=$(pkg-config --variable=plugindir clas12-systems)
gemc dc.yaml
```

也可通过命令行传入：

```shell
gemc dc.yaml -plugin_path=/path/to/clas12-systems/lib
```

如果找不到插件，GEMC 会在输出错误时同时打印 `GEMC_PLUGIN_PATH` 的当前值，以帮助
诊断路径问题。

Meson 构建的安装前缀中提供了一个 pkg-config 文件，可通过它查询插件目录：

```shell
# After: meson install -C build --prefix=/my/clas12/prefix
export PKG_CONFIG_PATH=/my/clas12/prefix/lib/pkgconfig:$PKG_CONFIG_PATH
export GEMC_PLUGIN_PATH=$(pkg-config --variable=plugindir clas12-systems)
```

<br/>


## 插件构建模型

系统插件使用注册表模式：

1. 探测器专用的 `geometry_src/<system>/plugin/meson.build` 向 `clas12_plugins` 追加字典。
2. 顶层 `meson.build` 是唯一将这些条目转换为待安装共享库的位置。
3. 安装的 GEMC 插件必须使用 `.gplugin` 后缀。

这样可使各 CLAS12 系统的插件安装保持一致，并避免每个探测器各自设计一套构建
逻辑。

### 日志模板

下一版本即将推出：插件日志使用以完整消息为单位的 `GLogger` API。请保持英文
句子完整，并通过编号占位符传入值：

```cpp
log->info(1, "Loaded %1 constants for run %2.", count, runno);
```

`debug`、`warning`、`error` 和 `critical` 使用相同的占位符规则。请使用匹配的
GEMC 头文件重新构建插件；原有的拼接式调用必须迁移。动态诊断文本可通过
`log->warning("%1", text)` 作为值传入，使其中的百分号保持字面含义。

生成的英文消息目录位于 `translations/en.yaml`；`translations/catalog.yaml` 指定
负责这些消息的插件源文件。可使用同级 GEMC 源码树中的共享提取器重新生成或检查消息目录：

```shell
../src/build/subprojects/pygemc/python_env/bin/python ../src/ci/extract_messages.py extract --root .
../src/build/subprojects/pygemc/python_env/bin/python ../src/ci/extract_messages.py extract --root . --check
../src/build/subprojects/pygemc/python_env/bin/python ../src/ci/extract_messages.py validate-tree --root .
```

请在 C++ 中编辑英文消息，而不要编辑生成的消息目录。关于翻译验证，请参阅
[消息目录指南](https://github.com/gemc/src/blob/main/translations/README.md)。
运行时日志会自动选择语言；`-language=it` 选择意大利语，`-language=en`
强制使用英语。缺失的消息保留英文文本。Meson 将插件消息目录安装到
`<prefix>/share/gemc/translations/clas12` 下；现有的插件搜索路径也可用于发现其他安装
前缀下的消息目录。请使用匹配的 GEMC 头文件和新的 `glogging` 库重新构建插件。共享的
Claude/Codex 工作流通过现有的工作日 cron 任务生成各语言消息目录；其
`gemc/clas12-messages` 条目使用经过验证、可恢复的批次，并跟踪源 git 提交。
Test 工作流还会在不使用智能体的情况下验证每个生成的消息目录，检查必需的语言文件、
键、占位符、百分号转义以及空白字符。对于缺失的消息，会报告覆盖情况并回退到英文；
翻译准确性仍由智能体审查。

<br/>

## 磁场

CLAS12 使用**基于磁场图的**磁场——即实测的螺线管和环形磁铁磁场图——而非解析
模型。磁场由 `plugins/field/` 下的 `gfieldclas12-cmag` 插件提供，该插件通过 David Heddle 的
[cMag](https://github.com/JeffersonLab/clas12-cmag) 库
（即 `clas12-cmag` 子项目）读取 CLAS12 螺线管和环形磁铁的二进制磁场图，并在每个步进点返回合成磁场。

磁场通过核心 GEMC 的通用 `gfields` 节点配置，使用
`type: clas12-cmag` 选择此插件：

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

`global_field` 的值是配置的磁场名称（上例中的 `clas12`），而不是螺线管或环形磁铁的磁场图名称。
磁场图名称和各自的缩放因子属于 `gfields` 条目。这以显式的
`torus`、`solenoid`、`torus_scale` 和 `solenoid_scale` 参数，取代了 GEMC2 的
`global_field: Symm_solenoid_...:Symm_torus_...` 写法以及旧的硬编码
`binary_torus` / `binary_solenoid` 缩放目标。

任何额外的标量键（各磁场图的位移、整体原点/旋转、`interpolation`）都会
原样转发给插件。

磁场图来自 `magfield` git-lfs 子项目，并在 `meson
install` 期间复制到 `<prefix>/fields`（见 `meson/install_fields.py`）；插件从安装在其相邻位置的
`fields` 目录（`<plugin_dir>/../fields`）读取磁场图。使用 `-Duse-fields-location=<dir>` 配置时，
会跳过该子项目，转而使用现有的磁场图目录（不会克隆或安装任何内容）。运行时不需要
`FIELD` 或 `FIELD_DIR` 环境变量；可通过显式的 `dir` 参数覆盖该位置。

<br/>

## 流式读出（SRO）

**下一版本即将推出。** CLAS12 系统可以输出 JLAB DAQ 二进制格式的流式读出（SRO）帧，
替代普通事件输出，或与之同时输出。GEMC 负责通用的 `sro` 流输出器；系统插件
通过在其数字化器旁导出 `GSROImplementationFactory` 来提供有效载荷。目前只有 **FT-Cal**
提供 SRO 有效载荷（通过 `ft_cal.gplugin`）；其他 FT 数字化器保持普通输出，不提供 SRO
模型。

要从命令行启用 SRO，请选择 `sro` 流输出格式和提供有效载荷的
插件，并为采集设置非零的事件时间宽度：

```shell
gemc geometry_src/ft/ft.yaml -n=10000 \
  -gstreamer='[{format: sro, filename: ftcal_sro, implementation: ft_cal}]' \
  -eventTimeWidth='10*ns'
```

- `format: sro` 选择 GEMC 的 SRO 流输出器；`implementation: ft_cal` 指定产生
  有效载荷的插件；`filename` 是输出文件的基名。
- `-eventTimeWidth` 设置采集时间线上连续事件之间的间隔。其默认值为零，
  此时 SRO 运行会被拒绝，因此必须显式设置（上面的 `10*ns` 仅为示例，并非实测的 CLAS12 束流
  参数）。普通输出运行不需要此设置。
- 输出文件按机箱分别写入 `<basename>_r<resolved_run>_crate<crate>.ev`；重复使用相同的基名和运行编号
  会覆盖这些文件。

FT 引导注册器 `ft.gplugin` 为 `ft_cal.gplugin` 提供选项，因此不需要额外的选项节点。
关于转换表约定、工作线程计时模型（包括 `ft_cal_sro_min_signal_time`）、二进制布局以及
`sro` 测试套件，请参阅 [`geometry_src/sro/README.md`](geometry_src/sro/README.md)；
移植的 DAQ 定义及其来源位于 [`geometry_src/sro/daq/README.md`](geometry_src/sro/daq/README.md)。

<br/>

## 验证

对于每个移植的探测器，请同时验证生成的数据库记录和运行时几何行为。

建议检查以下项目：

- 将生成的几何记录与 [`gemc/clas12Tags`](https://github.com/gemc/clas12Tags) 中
  `geometry_source/<system>` 下的 GEMC2 参考数据进行比较。
- 确认双方共有字段中的名称、母体、描述、位置、旋转、实体、参数和材料
  均匹配。
- 验证运行编号和变体映射位于各自的系统目录中。
- 在运行完整的 Geant4 模拟之前，使用 PyVista 导出进行快速放置检查。
- 当探测器已有足够的几何可供检查时，以批处理和 GUI 模式运行 GEMC。

对于 DC，生成的默认几何应与以下内容逐个词元匹配：

```text
https://github.com/gemc/clas12Tags/blob/main/geometry_source/dc/dc__geometry_default.txt
```

已知的 DC 预期行为：

- 默认运行编号为 `11`
- 所有 DC 几何体都使用 `g4placement_type = "passive"`
- 有序旋转保留为 `ordered: ...`
- 不支持已废弃的 `original` 变体

<br/>

## CI 与发布

下一版本即将推出：所有容器工作流都在 [`gemc/g4install`](https://github.com/gemc/g4install)
发布的 Geant4 基础镜像上，从源码构建 GEMC 和 CLAS12 系统。
[工作流指南](.github/workflows/README.md) 说明了触发条件、部署授权、
跨仓库约定、权限、重试以及预期会跳过的运行。

相关自动化工作流：

| 工作流                | 用途                                                                                |
|-----------------------|-------------------------------------------------------------------------------------|
| `deploy.yml`          | 在 Geant4 基础镜像中构建 GEMC 和 CLAS12 系统，然后发布镜像                             |
| `pr-docker-image.yml` | 为每个 PR 构建预览镜像，使审查者无需本地构建即可测试该分支                             |
| `sanitize.yml`        | 对 CLAS12 系统运行检测器构建，不对第三方子项目启用检测器                               |
| `codeql.yml`          | 静态分析                                                                            |
| `doxygen.yml`         | 文档生成                                                                            |
| `binary_tarballs.yml` | 部署后重新构建 GEMC 并进行冒烟测试                                                    |
| `dev_release.yml`     | 开发版发布自动化                                                                    |

部署镜像使用以下命名模式：

```text
ghcr.io/gemc/clas12-systems:<gemc-tag>-<os>-<version>[-<arch>]
```

基础镜像来自：

```text
ghcr.io/gemc/g4install
```

每个拉取请求还会额外发布一个由该分支构建、可直接运行的多架构预览镜像
（`ghcr.io/gemc/clas12-systems:<gemc-tag>-almalinux-<version>-pr-<number>`），使作者和审查者
无需本地构建即可测试它——参见贡献指南中的[预览容器镜像](CONTRIBUTING.md#preview-container-image)。
拉取请求关闭时，该镜像会自动删除。

<br/>


## 文档

- [CI 工作流指南](.github/workflows/README.md)
- [GEMC 主页](https://gemc.github.io/home/)
- [Python API 仓库](https://github.com/gemc/pygemc)
- [GEMC2 / CLAS12 仓库](https://github.com/gemc/clas12Tags)
