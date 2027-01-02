<p align="right"><a href="../README.md">Package database ↑</a></p>

# augeas

**[Package identity](../../docs/package-documentation.md#package-identity):** `augeas` · [upstream](https://augeas.net/) · LGPL-2.1-or-later · **Environment:** Other. [Package Epic #535](https://github.com/Nijida-Studio/Daruma-Project/issues/535) · [Work task #545](https://github.com/Nijida-Studio/Daruma-Project/issues/545).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="augeas.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

Augeas reads configuration files into a tree and saves edits while preserving comments and formatting. The main package includes libaugeas, libfa, the matching lenses and the commands augtool, augparse, augmatch, augprint and fadot. Use `augtool --help` to explore the CLI. The development package provides headers and pkg-config data for C API consumers such as Zypper.

## Deutsch

Augeas liest Konfigurationsdateien als Baum ein und erhält beim Speichern Kommentare und Formatierung. Das Hauptpaket enthält libaugeas, libfa, die zugehörigen Linsen sowie augtool, augparse, augmatch, augprint und fadot. `augtool --help` zeigt die Kommandozeilenoptionen. Das Entwicklungspaket stellt Header und pkg-config-Daten für die C-Schnittstelle bereit, die etwa Zypper nutzt.

## 日本語

Augeas は設定ファイルをツリーとして読み込み、コメントや書式を保ちながら変更を保存します。基本パッケージには libaugeas、libfa、対応するレンズと augtool、augparse、augmatch、augprint、fadot が含まれます。`augtool --help` で使い方を確認できます。開発用パッケージは Zypper などが C API を利用するためのヘッダーと pkg-config データを提供します。

| RPM | English | Deutsch | 日本語 |
| --- | --- | --- | --- |
| `augeas-devel` | Headers and linker metadata | Header und Linkerdaten | ヘッダーとリンク情報 |
| `augeas-static-devel` | Static archives | Statische Archive | 静的ライブラリ |
| `augeas-debug` | dSYM bundles | dSYM-Symbole | デバッグシンボル |
| `augeas-debugsrc` | Matching sources | Zugehörige Quellen | 対応するソース |
| `augeas-doc` | README, credits and release notes | README, Mitwirkende und Versionshinweise | README、謝辞、リリースノート |

## Package status

**English:** Release 4 passed the local DBS build and both upstream suites. All six signed binary RPMs are installed and verified on Sallah. Clean-guest integration and publication remain pending.

**Deutsch:** Release 4 bestand den lokalen DBS-Build und beide Upstream-Testsuiten. Alle sechs signierten Binär-RPMs sind auf Sallah installiert und verifiziert. Prüfung im frischen Gastsystem und Veröffentlichung stehen aus.

**日本語:** リリース 4 はローカルの DBS ビルドと両方のテストスイートに合格しました。署名済みの6つのバイナリ RPM は Sallah にインストールされ、検証済みです。クリーンなゲスト環境での統合確認と公開は未実施です。

## Known errors

- **2027-01-02 · [1.15.0-4](knownerrors-1.15.0-4.md)** — The gnulib Darwin locale correction passed the original multithreaded test.
