<p align="right"><a href="../README.md">Package database ↑</a></p>

# ruby-erubi

**[Package identity](../../docs/package-documentation.md#package-identity):** `ruby-erubi` · [upstream](https://github.com/jeremyevans/erubi) · MIT · **Environment:** Other. [Package Epic #497](https://github.com/Nijida-Studio/Daruma-Project/issues/497) · [Work task #499](https://github.com/Nijida-Studio/Daruma-Project/issues/499).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="ruby-erubi.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

Erubi is a small ERB-compatible template engine for Ruby, derived from Erubis. It has no additional runtime gem dependencies. Daruma supplies it as a package-specific provider for Asciidoctor and other template consumers. The main RPM contains the three library files, the real gem specification and license; the optional doc RPM contains the English upstream README and changelog. No German or Japanese upstream resources are available.

## Deutsch

Erubi ist eine kleine ERB-kompatible Template-Engine für Ruby, die aus Erubis hervorgegangen ist. Sie benötigt keine weiteren Laufzeit-Gems. Daruma stellt sie als paketspezifischen Anbieter für Asciidoctor und weitere Template-Anwendungen bereit. Das Haupt-RPM enthält die drei Bibliotheksdateien, die Gem-Spezifikation und Lizenz; das optionale doc-RPM enthält das englische Upstream-README und Änderungsprotokoll. Deutsche oder japanische Upstream-Ressourcen stehen nicht zur Verfügung.

## 日本語

Erubi は Erubis を基にした Ruby 用の小型 ERB 互換テンプレートエンジンです。追加の実行時 gem 依存関係はありません。Daruma では Asciidoctor などのテンプレート利用ソフトウェアの個別依存関係として提供します。メイン RPM はライブラリ 3 ファイル、gem 仕様、ライセンスを含み、任意の doc RPM は英語の upstream README と変更履歴を含みます。ドイツ語・日本語の upstream リソースはありません。

## Package status

**English:** 1.13.1-1 successfully completed the native DBS build. The unchanged original tests passed against source, staged and separately extracted payload with both Minitest 5.26.2 and 6.1.0: 100 runs, 173 assertions per profile, no failures, errors or skips. Both binary RPMs are locally signed, installed and verified; the unchanged suite also passed with the installed gem in both profiles. Clean-guest acceptance is pending.

**Deutsch:** 1.13.1-1 wurde erfolgreich mit dem nativen DBS gebaut. Die unveränderten Originaltests bestanden gegen Quellcode, Staging und separat entpackte Nutzlast jeweils mit Minitest 5.26.2 und 6.1.0: 100 Tests, 173 Assertions je Profil, keine Fehler oder übersprungenen Tests. Beide Binär-RPMs sind lokal signiert, installiert und verifiziert; die unveränderten Tests bestanden auch mit dem installierten Gem in beiden Profilen. VM-Abnahme steht aus.

**日本語:** 1.13.1-1 のネイティブ DBS ビルドが成功しました。元のテストをソース、ステージング、別途展開した RPM に対して Minitest 5.26.2 と 6.1.0 で実行し、各プロファイルで 100 件、173 アサーションに成功しました。失敗・エラー・スキップはありません。2 個のバイナリ RPM はローカルで署名・インストール・検証済みです。インストール済み gem でも両方のプロファイルで元のテストに成功しました。クリーンなゲストでの受け入れ試験は未完了です。

## Known errors

- **2027-01-01 · [1.10.0-1](knownerrors-1.10.0-1.md)** — Original functional tests and staged/extracted consumers green; local signed installation verified; clean-guest acceptance pending.

- **2027-01-01 · [1.13.1-1](knownerrors-1.13.1-1.md)** — Original functional tests and staged/extracted consumers green; local signed upgrade verified; clean-guest acceptance pending.
