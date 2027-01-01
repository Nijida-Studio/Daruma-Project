<p align="right"><a href="../README.md">Package database ↑</a></p>

# ruby-mini_mime

**[Package identity](../../docs/package-documentation.md#package-identity):** `ruby-mini_mime` · [upstream](https://github.com/discourse/mini_mime) · MIT · **Environment:** Other. [Package Epic #514](https://github.com/Nijida-Studio/Daruma-Project/issues/514) · [Work task #517](https://github.com/Nijida-Studio/Daruma-Project/issues/517).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="ruby-mini_mime.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

MiniMime is a small Ruby library for resolving MIME types by file name, extension or content type using its bundled database. It has no additional runtime gem dependencies. Daruma supplies it as a package-specific dependency of Cucumber, not for the build base. The main RPM contains the library, two original database files, gem metadata and license. The optional doc RPM contains the upstream English README and changelog; no German or Japanese upstream resources are available.

## Deutsch

MiniMime ist eine kleine Ruby-Bibliothek zur Auflösung von MIME-Typen anhand von Dateinamen, Dateiendungen oder Inhaltstypen mit ihrer mitgelieferten Datenbank. Sie benötigt keine weiteren Laufzeit-Gems. Daruma stellt sie als paketspezifische Abhängigkeit von Cucumber bereit, nicht für die Buildbasis. Das Haupt-RPM enthält die Bibliothek, beide Originaldatenbanken, die Gem-Metadaten und die Lizenz. Das optionale doc-RPM enthält das englische Upstream-README und Änderungsprotokoll; deutsche oder japanische Upstream-Ressourcen stehen nicht zur Verfügung.

## 日本語

MiniMime は同梱データベースを使用してファイル名、拡張子、コンテンツタイプから MIME タイプを検索する小型 Ruby ライブラリです。追加の実行時 gem 依存関係はありません。Daruma では Cucumber の個別依存関係として提供し、共通のビルド基盤には含めません。本体 RPM にはライブラリ、元のデータベース 2 ファイル、gem 仕様、ライセンスを収録します。任意の doc RPM には英語の upstream README と変更履歴を収録します。ドイツ語・日本語の upstream リソースはありません。

## Package status

**English:** 1.1.5-1 completed regular native DBS build. All nine original functional tests, including the full release-date MIME parity comparison, passed on Minitest 5.26.2 and 6.1.0 against source, staged and independently extracted RPM payload: 23 assertions in each profile, zero failures, errors or skips. The reference gems are fixed build-only source inputs, not installed or shipped in binary RPMs. Current-data parity and separate upstream lint remain unaccepted; see the linked record. Both binary RPMs are locally signed, installed and verified; the installed gem passed both full test profiles. Clean-guest acceptance is pending.

**Deutsch:** 1.1.5-1 wurde regulär mit dem nativen DBS gebaut. Alle neun ursprünglichen Funktionstests inklusive des vollständigen MIME-Paritätsvergleichs mit den Daten des Veröffentlichungsdatums bestanden mit Minitest 5.26.2 und 6.1.0 gegen Quellcode, Staging und separat entpackte RPM-Nutzlast: jeweils 23 Assertions, keine Fehler oder ausgelassenen Tests. Die Referenz-Gems sind fest definierte Testquellen im SRPM; sie werden nicht systemweit installiert oder in Binär-RPMs ausgeliefert. Parität mit aktuellen Daten und die separate Upstream-Lint-Prüfung sind noch nicht abgenommen. Beide Binär-RPMs sind lokal signiert, installiert und verifiziert; auch das installierte Gem bestand beide vollständigen Testprofile. VM-Abnahme steht aus.

**日本語:** 1.1.5-1 はネイティブ DBS による通常のビルドを完了しました。リリース時の MIME データとの完全な比較を含む元の機能テスト 9 件は、Minitest 5.26.2 と 6.1.0 の両方でソース、ステージング済み・展開済み RPM に対して成功しました。各 23 アサーション、失敗・エラー・スキップなし。参照 gem はビルド時専用の固定テストソースであり、システム全体へのインストールやバイナリ RPM への収録は行いません。最新データとの一致と別途の upstream lint は未確認です。2 個のバイナリ RPM はローカルで署名・インストール・検証済みです。インストール済み gem でも両方のテストに成功しました。クリーンなゲストでの受け入れ試験は未完了です。

## Known errors

- **2027-01-01 · [1.1.5-1](knownerrors-1.1.5-1.md)** — Full release-date functional parity verified; current database parity fails for multipart/dot-prefixed extensions; local signed installation verified.
