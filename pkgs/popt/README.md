# Popt · コマンドラインオプション解析ライブラリ

[English](#english) · [Deutsch](#deutsch) · [日本語](#日本語) · [Package status / Paketstatus / パッケージの状態](#package-status) · [Catalog records / Katalogeinträge / カタログ情報](#catalog-records)

[Work task #409](https://github.com/Nijida-Studio/Daruma-Project/issues/409)

## English

Popt is an MIT-licensed C library for command-line option parsing. It is not a stand-alone command-line application. Daruma uses native arm64 Popt, notably through RPM, and packages upstream release [1.19](https://github.com/rpm-software-management/popt). `popt-1.19-5` is a successfully built, **unpublished candidate**, not yet installed or accepted in a clean guest. The historic `drm-popt` 1.19-4 SPEC remains intact until the controlled migration is approved.

| Package | Contents / role |
| --- | --- |
| `popt` | Versioned shared library, license; runtime (including RPM6). |
| `popt-devel` | Header, unversioned linker symlink, pkg-config metadata, section 3 manual. Ordinary dynamic linking. |
| `popt-static-devel` | Popt archive; requires `popt-devel` and the existing libiconv/gettext devel providers. Static Popt linking works with dynamic iconv/intl; a wholly static dependency closure is not available. |
| `popt-debug` | Matching arm64 dSYM of the shared library. |
| `popt-debugsrc` | Five compiled library translation units, included C/header files and generated config.h at the mapped source path. |
| `popt-doc` | README, credits, original upstream PDF. |
| `popt-lang` | 36 original gettext message catalogs; optional localized diagnostics/help. |

**Environment role:** neither `daruma-base-system` (host capability contract) nor `daruma-skeleton` declares Popt directly. The provisional `daruma-build-environment-base-system` requires RPM6 and the common packaging tools, and `daruma-build-system` also requires RPM. Installed `drm-rpm` 6.1.1-1 currently requires both `drm-popt` and `pkgconfig(popt)`, so the native RPM dependency closure supplies Popt runtime and devel, rather than adding Popt, docs/debug/lang or static-devel as direct Virgin requirements. For the rolling distribution, ordinary applications may require just the runtime, with development, documentation, translations, and diagnostic packages installed on demand. BuildRequires use the native GCC, SDK, GNU libiconv and gettext development providers, pkgconf, patch, make and archive tooling. Original functional tests require no additional external test-provider packages. Apple system facilities remain host prerequisites, not bundled RPM content.

**Migration:** candidate runtime provides `drm-popt = 1.19-5` and obsoletes `drm-popt < 1.19-5`; `pkgconfig(popt)` belongs to `popt-devel`. When moving from installed 1.19-4, include runtime+devel and optionally new documentation/localization/debug/static packages. The old monolithic RPM's installed paths must not be co-owned by two packages. Candidate file lists and capability closure are checked; a real signed isolated upgrade and clean guest rebuild remain pending. Do not install the candidate on the live bootstrap or publish without maintainer approval.

See [releases](releases.md), [patches](patches.md), and [known limitations for 1.19-5](knownerrors-1.19-5.md). Historical bootstrap work: [#98](https://github.com/Nijida-Studio/Daruma-Project/issues/98), [#104](https://github.com/Nijida-Studio/Daruma-Project/issues/104), [#15](https://github.com/Nijida-Studio/Daruma-Project/issues/15). Source release and version metadata stay together in this package directory.

## Deutsch

Popt ist eine C-Bibliothek unter der MIT-Lizenz zur Verarbeitung von Kommandozeilenoptionen, kein eigenständiges Kommando. Daruma verwendet die native arm64-Bibliothek unter anderem für RPM. Grundlage ist die Upstream-Version [1.19](https://github.com/rpm-software-management/popt). `popt-1.19-5` ist ein erfolgreich gebauter, **noch nicht veröffentlichter Kandidat**; keine Installation und keine Abnahme im sauberen Gast. Das bisherige SPEC `drm-popt` 1.19-4 bleibt bis zur freigegebenen Migration unverändert erhalten.

| Paket | Inhalt / Aufgabe |
| --- | --- |
| `popt` | Versionierte dynamische Bibliothek samt Lizenz; Laufzeit (u. a. RPM6). |
| `popt-devel` | Header, unversionierter Linker-Symlink, pkg-config-Metadaten, Manpage Abschnitt 3; dynamisches Linken. |
| `popt-static-devel` | Statisches Popt-Archiv; benötigt `popt-devel` und die vorhandenen libiconv-/gettext-Devel-Provider. Popt kann statisch eingebunden werden, während iconv/intl dynamisch bleiben; eine vollständig statische Abhängigkeitskette ist nicht verfügbar. |
| `popt-debug` | Passendes arm64-dSYM der dynamischen Bibliothek. |
| `popt-debugsrc` | Fünf kompilierte Übersetzungseinheiten, eingebundene C-/Headerdateien und generierte config.h am eingebetteten Quellpfad. |
| `popt-doc` | README, Credits und originales Upstream-PDF. |
| `popt-lang` | 36 originale gettext-Sprachkataloge für optionale lokalisierte Meldungen/Hilfe. |

**Rolle in den Umgebungen:** weder `daruma-base-system` (macOS-Host-Systemvertrag) noch `daruma-skeleton` benötigt Popt direkt. Das vorläufige `daruma-build-environment-base-system` verlangt RPM6 und die üblichen Paketwerkzeuge; `daruma-build-system` benötigt ebenfalls RPM. Installiertes `drm-rpm` 6.1.1-1 verlangt derzeit `drm-popt` und `pkgconfig(popt)`. Damit gelangen Popt-Laufzeit und Devel transitiv über RPM in Virgin, ohne zusätzliche direkte Virgin-Abhängigkeiten für Popt, Dokumentation, Debug, Sprachkataloge oder Static-Devel. In der Rolling Distribution benötigen Anwendungen normalerweise nur die Laufzeit; weitere Pakete werden nach Bedarf installiert. BuildRequires umfassen nativen GCC/SDK, GNU libiconv- und gettext-Devel, pkgconf, patch, make und Archivwerkzeuge. Keine zusätzlichen externen Testprovider für die Originaltests. Apple-Systemfunktionen sind Host-Voraussetzungen, kein Bestandteil des RPM.

**Migration:** der Kandidat bietet `drm-popt = 1.19-5` und ersetzt über `Obsoletes` ältere `drm-popt`-Pakete; `pkgconfig(popt)` liegt in `popt-devel`. Bei der Umstellung von 1.19-4 Laufzeit und Devel gemeinsam vorsehen, weitere Teilpakete optional. Keine doppelte Eigentümerschaft an alten monolithischen Dateien. Metadaten und Dateilisten sind geprüft; echte signierte Transaktion und Neubau im sauberen Gast stehen noch aus. Ohne Freigabe weder auf dem laufenden Bootstrap installieren noch veröffentlichen.

Siehe [Release-Historie](releases.md), [Patches](patches.md) und [bekannte Einschränkungen 1.19-5](knownerrors-1.19-5.md). Frühere Bootstrap-Aufgaben: [#98](https://github.com/Nijida-Studio/Daruma-Project/issues/98), [#104](https://github.com/Nijida-Studio/Daruma-Project/issues/104), [#15](https://github.com/Nijida-Studio/Daruma-Project/issues/15). Die Upstream-Versionen und Releases gehören dauerhaft zu dieser Paketidentität.

## 日本語

Popt はコマンドラインオプションを解析する MIT ライセンスの C ライブラリです。単独で実行するコマンドではありません。Daruma では、とくに RPM 用のネイティブ arm64 ライブラリとして使用します。アップストリームは [1.19](https://github.com/rpm-software-management/popt) です。`popt-1.19-5` はビルド済みの**未公開の候補版**です。インストールとクリーンなゲスト環境での受け入れ確認は未実施です。移行が承認されるまで従来の `drm-popt` 1.19-4 の SPEC は変更しません。

| パッケージ | 内容・役割 |
| --- | --- |
| `popt` | バージョン付き共有ライブラリとライセンス。RPM6 などの実行時依存。 |
| `popt-devel` | ヘッダー、リンク用シンボリックリンク、pkg-config 情報、セクション 3 のマニュアル。 |
| `popt-static-devel` | Popt の静的アーカイブ。`popt-devel` と現在の libiconv・gettext 開発パッケージが必要です。Popt の静的リンクは可能ですが、iconv/intl は動的リンクです。完全静的な依存関係は未対応です。 |
| `popt-debug` | 共有ライブラリに対応する arm64 dSYM。 |
| `popt-debugsrc` | 実際にコンパイルした 5 個の翻訳単位、インクルードされた C・ヘッダーファイル、生成された config.h。 |
| `popt-doc` | 上流の README、クレジット、PDF マニュアル。 |
| `popt-lang` | 上流の gettext メッセージカタログ 36 個。翻訳済みの診断やヘルプは任意です。 |

**環境内の役割：** `daruma-base-system` と `daruma-skeleton` は Popt を直接要求しません。暫定版 `daruma-build-environment-base-system` は RPM6 と一般的なパッケージ作成ツールを要求し、`daruma-build-system` も RPM を要求します。現在の `drm-rpm` 6.1.1-1 は `drm-popt` と `pkgconfig(popt)` の両方を要求するため、Popt の実行時パッケージと開発パッケージは RPM の依存関係として Virgin に含まれます。ドキュメント、デバッグ、翻訳、静的開発用の各パッケージは Virgin の直接依存ではありません。通常の利用者は必要な実行時パッケージだけを、開発者などは必要に応じて追加パッケージを導入します。ビルドにはネイティブ GCC、SDK、GNU libiconv・gettext 開発用パッケージ、pkgconf、patch、make、アーカイブツールが必要です。元のテストに追加の外部テストパッケージは不要です。Apple のシステム機能はホストの前提条件であり、RPM に同梱しません。

**移行：** 候補版の実行時パッケージは `drm-popt = 1.19-5` を提供し、`Obsoletes` で古い `drm-popt` を置き換えます。`pkgconfig(popt)` は `popt-devel` に含まれます。1.19-4 からの移行時は両方を導入対象とし、その他は任意です。ファイルの二重所有を防止します。メタデータとファイル一覧は検証済みですが、署名済み RPM によるクリーンなゲストでの実際の更新と再ビルドは未実施です。管理者の承認なしにインストールや公開を行いません。

[リリース履歴](releases.md)、[パッチ](patches.md)、[1.19-5 の既知の制限事項](knownerrors-1.19-5.md)。従来のブートストラップ作業：[#98](https://github.com/Nijida-Studio/Daruma-Project/issues/98)、[#104](https://github.com/Nijida-Studio/Daruma-Project/issues/104)、[#15](https://github.com/Nijida-Studio/Daruma-Project/issues/15)。

## Package status

| Field | Value |
| --- | --- |
| Upstream version / Daruma release | 1.19 / 5 |
| Local candidate | Built and tested; seven unsigned RPMs, one SRPM; not installed |
| Installed bootstrap | `drm-popt` 1.19-4 |
| Public release | Not published; clean-guest upgrade and rebuild pending |
| Parallel versions | Ordinary package updates; no separate multiversion layout |
| Source patches | Two Daruma-maintained upstream-bug candidates; see [patches.md](patches.md) |

## Catalog records

| Record | Work |
| --- | --- |
| Package Epic | [#401](https://github.com/Nijida-Studio/Daruma-Project/issues/401) |
| Stage 6 Documentation Item | [#402](https://github.com/Nijida-Studio/Daruma-Project/issues/402) |
| [SPEC](popt.spec), patch inputs and debug helper | [#403](https://github.com/Nijida-Studio/Daruma-Project/issues/403) |
| [Package description](README.md) | [#409](https://github.com/Nijida-Studio/Daruma-Project/issues/409) |
| [Environment roles](environment.md) | [#410](https://github.com/Nijida-Studio/Daruma-Project/issues/410) |
| [Release history](releases.md) | [#411](https://github.com/Nijida-Studio/Daruma-Project/issues/411) |
| [Patch descriptions](patches.md) | [#412](https://github.com/Nijida-Studio/Daruma-Project/issues/412) |
| [Known errors / acceptance limits](knownerrors-1.19-5.md) | [#413](https://github.com/Nijida-Studio/Daruma-Project/issues/413) |
