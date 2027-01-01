<p align="right"><a href="../README.md">Package database ↑</a></p>

# popt

**[Package identity](../../docs/package-documentation.md#package-identity):** `popt` · [upstream](https://github.com/rpm-software-management/popt) · MIT · **Environment:** Build Base System. [Package Epic #401](https://github.com/Nijida-Studio/Daruma-Project/issues/401) · [Work task #409](https://github.com/Nijida-Studio/Daruma-Project/issues/409).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="popt.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
    <tr><td><a href="releases.md">Release history</a></td><td><a href="#deutsch">Deutsch</a></td></tr>
    <tr><td><a href="patches.md">Patches</a></td><td><a href="#日本語">日本語</a></td></tr>
    <tr>
      <td><a href="#known-errors">Known errors /<br>Acceptance limits</a></td>
      <td><a href="#package-status">Package status /<br>Paketstatus /<br>パッケージの状態</a></td>
    </tr>
  </tbody>
</table>

<br clear="all">

## English

Popt is a small C library for processing command-line options. It supports short and long options, aliases and generated help text; it is not a stand-alone command-line tool. Daruma uses it notably as a dependency of RPM 6. Native programs can use the library through its public C interface and pkg-config metadata.

```sh
pkg-config --cflags --libs popt
```

The runtime RPM includes the shared library, license and default Daruma languages: English (upstream source-language fallback), German and Japanese. Optional `popt-devel`, `popt-static-devel`, `popt-debug`, `popt-debugsrc`, `popt-doc` and `popt-lang` packages provide development files, the static Popt archive, matching Mach-O symbols and source, documentation and 34 additional translation catalogs. The static Popt archive can be linked with the existing dynamic iconv/intl providers; a wholly static dependency closure is not available. Release 5 adopts the upstream package name, splits the payload and corrects pkg-config metadata.

## Deutsch

Popt ist eine kleine C-Bibliothek zur Verarbeitung von Kommandozeilenoptionen. Sie unterstützt kurze und lange Optionen, Aliasse und automatisch erzeugte Hilfetexte und ist kein eigenständiges Kommando. Daruma verwendet sie insbesondere als Abhängigkeit von RPM 6. Native Programme können die Bibliothek über ihre öffentliche C-Schnittstelle und pkg-config-Metadaten einbinden.

```sh
pkg-config --cflags --libs popt
```

Das Hauptpaket enthält die dynamische Bibliothek, Lizenz und die Daruma-Standardsprachen: Englisch (Upstream-Quelltexte als Rückfall), Deutsch und Japanisch. Die optionalen Pakete `popt-devel`, `popt-static-devel`, `popt-debug`, `popt-debugsrc`, `popt-doc` und `popt-lang` enthalten Entwicklungsdateien, das statische Popt-Archiv, passende Mach-O-Debugsymbole und Quellen, Dokumentation und 34 weitere Sprachkataloge. Das statische Popt-Archiv lässt sich mit den vorhandenen dynamischen iconv-/intl-Bibliotheken linken; eine vollständig statische Abhängigkeitskette ist nicht verfügbar. Release 5 übernimmt den Upstream-Paketnamen, trennt die Teilpakete und korrigiert die pkg-config-Metadaten.

## 日本語

Popt はコマンドラインオプションを解析する小さな C ライブラリです。短いオプションと長いオプション、エイリアス、ヘルプテキストの自動生成をサポートします。単独で実行するコマンドではありません。Daruma ではとくに RPM 6 の依存ライブラリとして使用します。ネイティブプログラムは公開 C インターフェースと pkg-config のメタデータを利用できます。

```sh
pkg-config --cflags --libs popt
```

メインパッケージには共有ライブラリ、ライセンス、Daruma の標準言語（英語は upstream の原文によるフォールバック、ドイツ語、日本語）が含まれます。任意の `popt-devel`、`popt-static-devel`、`popt-debug`、`popt-debugsrc`、`popt-doc`、`popt-lang` には開発用ファイル、Popt の静的アーカイブ、対応する Mach-O デバッグシンボルとソース、ドキュメント、その他の 34 個の翻訳カタログが含まれます。Popt の静的アーカイブは既存の動的 iconv/intl ライブラリとリンクできますが、依存関係を含む完全な静的リンクには対応していません。Daruma リリース 5 では上流のパッケージ名を採用し、サブパッケージの分割と pkg-config のメタデータの修正を行いました。

## Package status

**English:** Version 1.19, Daruma release 5, was built, tested, signed with the local build key and installed successfully as seven RPMs. It has not been publicly released. The existing `../drm-popt/drm-popt.spec` is the historical bootstrap release 4, superseded locally and retained until clean-guest migration is accepted. Both refer to one package identity. Release 6 was rebuilt, locally signed, and installed successfully with German and Japanese in its main RPM; clean-guest acceptance remains pending.

**Deutsch:** Version 1.19, Daruma-Release 5, wurde gebaut, getestet, mit dem lokalen Build-Schlüssel signiert und erfolgreich als sieben RPMs installiert. Eine öffentliche Veröffentlichung ist noch nicht erfolgt. Der bisherige SPEC `../drm-popt/drm-popt.spec` beschreibt den lokal abgelösten Bootstrap-Release 4 und bleibt bis zur Abnahme der Migration in einer sauberen VM vorläufig erhalten. Beide gehören zur selben Paketidentität. Release 6 wurde mit Deutsch und Japanisch im Hauptpaket lokal gebaut, signiert und erfolgreich installiert; die Abnahme in einer sauberen VM steht noch aus.

**日本語:** バージョン 1.19、Daruma リリース 5 はビルド、テスト、ローカルビルド鍵による署名、7 個の RPM のインストールが完了しています。一般公開はまだ行っていません。`../drm-popt/drm-popt.spec` はローカルで置き換えられたブートストラップ・リリース 4 の SPEC で、クリーンな VM で移行が確認されるまで一時的に残します。どちらも同じパッケージです。リリース 6 はメイン RPM にドイツ語と日本語を収録してローカルでビルド・署名・インストール済みです。クリーンなゲスト環境での受け入れ試験は未完了です。

## Known errors

- **2027-01-01 · [1.19-5](knownerrors-1.19-5.md)** — Two corrected pkg-config metadata defects; no unresolved runtime bug established. Local migration verified; clean-guest acceptance pending.
- **2027-01-01 · [1.19-6](knownerrors-1.19-6.md)** — Default-language partition and local signed upgrade verified; clean-guest acceptance pending.
