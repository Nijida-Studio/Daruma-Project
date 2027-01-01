<p align="right"><a href="../README.md">Package database ↑</a></p>

# ruby-memoist3

**[Package identity](../../docs/package-documentation.md#package-identity):** `ruby-memoist3` · [upstream](https://github.com/honzasterba/memoist) · MIT · **Environment:** Other. [Package Epic #521](https://github.com/Nijida-Studio/Daruma-Project/issues/521) · [Work task #524](https://github.com/Nijida-Studio/Daruma-Project/issues/524).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="ruby-memoist3.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

Memoist3 is a Ruby 3-compatible fork of Memoist for memoizing method invocations. The gem name is `memoist3`, but the library is loaded using `require "memoist"`. It has no additional runtime gem dependencies. Daruma supplies it as a package-specific dependency of sys-uname, not for the build base. The main RPM contains two library files, real gem metadata and license; the optional doc RPM contains the English upstream README and changelog. No German or Japanese upstream resources are available.

## Deutsch

Memoist3 ist ein Ruby-3-kompatibler Fork von Memoist zur Zwischenspeicherung von Ergebnissen von Methodenaufrufen. Das Gem heißt `memoist3`, die Bibliothek wird mit `require "memoist"` geladen. Sie benötigt keine weiteren Laufzeit-Gems. Daruma stellt sie als paketspezifische Abhängigkeit von sys-uname bereit, nicht für die Buildbasis. Das Haupt-RPM enthält zwei Bibliotheksdateien, die Gem-Metadaten und die Lizenz; das optionale doc-RPM enthält das englische Upstream-README und Änderungsprotokoll. Deutsche oder japanische Upstream-Ressourcen stehen nicht zur Verfügung.

## 日本語

Memoist3 はメソッド呼び出しの結果をキャッシュする Memoist の Ruby 3 互換フォークです。gem 名は `memoist3`、ライブラリは `require "memoist"` で読み込みます。追加の実行時 gem 依存関係はありません。Daruma では sys-uname の個別依存関係として提供し、共通のビルド基盤には含めません。本体 RPM にはライブラリ 2 ファイル、gem 仕様、ライセンスを収録し、任意の doc RPM には英語の upstream README と変更履歴を収録します。ドイツ語・日本語の upstream リソースはありません。

## Package status

**English:** 1.0.0-1 completed regular native DBS build. The unchanged original Rake functional suite and staged and separately extracted payload passed with the declared Minitest 5 series: 32 runs, 152 assertions, no failures, errors or skips. Both binary RPMs are locally signed, installed and verified; the installed original suite passed all 32 tests and 152 assertions. Clean-guest acceptance is pending.

**Deutsch:** 1.0.0-1 wurde regulär mit dem nativen DBS gebaut. Die unveränderten ursprünglichen Rake-Funktionstests sowie Staging und separat entpackte RPM-Nutzlast bestanden mit der deklarierten Minitest-5-Serie: 32 Tests, 152 Assertions, keine Fehler oder ausgelassenen Tests. Beide Binär-RPMs sind lokal signiert, installiert und verifiziert; die Originaltests der installierten Bibliothek bestanden mit 32 Tests und 152 Assertions. VM-Abnahme steht aus.

**日本語:** 1.0.0-1 はネイティブ DBS による通常のビルドを完了しました。宣言された Minitest 5 系で、元の Rake 機能テスト、ステージング済み、および展開済み RPM テストは 32 件、152 アサーションに成功し、失敗・エラー・スキップはありません。両方のバイナリ RPM はローカル署名済み、インストール済み、検証済みです。インストール後の元のテストも 32 件、152 アサーションに成功しました。クリーンなゲストでの受け入れ試験は未完了です。

## Known errors

- **2027-01-01 · [1.0.0-1](knownerrors-1.0.0-1.md)** — Original functional tests and staged/extracted consumers green; signed local installation and original installed suite verified.
