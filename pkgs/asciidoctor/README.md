<p align="right"><a href="../README.md">Package database ↑</a></p>

# asciidoctor

**[Package identity](../../docs/package-documentation.md#package-identity):** `asciidoctor` · [upstream](https://asciidoctor.org/) · MIT · **Environment:** Other. [Package Epic #424](https://github.com/Nijida-Studio/Daruma-Project/issues/424) · [Work task #429](https://github.com/Nijida-Studio/Daruma-Project/issues/429).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="asciidoctor.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

Asciidoctor is a pure Ruby processor for AsciiDoc documents. It converts source text into HTML, DocBook and roff manual pages. Daruma uses it as a package-specific build tool for libzypp's manual pages, not as a common build-base component. The proposed noarch RPM includes the CLI, Ruby gem implementation and specification, manual page and license. Optional converters and syntax highlighters remain separate. The original source gem is retained in the source RPM, not duplicated in the installed RubyGems cache.

```sh
asciidoctor guide.adoc
asciidoctor -b manpage -d manpage example.1.adoc
```

## Deutsch

Asciidoctor ist ein in Ruby geschriebener Prozessor für AsciiDoc-Dokumente. Er wandelt Quelltext in HTML, DocBook und roff-Handbuchseiten um. Daruma verwendet ihn als paketspezifisches Buildwerkzeug für die Handbuchseiten von libzypp, nicht als Bestandteil der allgemeinen Buildbasis. Das vorgesehene noarch-RPM enthält die Kommandozeile, die Ruby-Gem-Implementierung mit Spezifikation, die Handbuchseite und die Lizenz. Optionale Konverter und Syntaxhervorhebungen bleiben getrennt. Das ursprüngliche Quell-Gem bleibt im Source-RPM erhalten, ohne als redundantes Installationsarchiv im RubyGems-Cache mitgeliefert zu werden.

## 日本語

Asciidoctor は Ruby で実装された AsciiDoc 文書処理ツールです。ソーステキストを HTML、DocBook、roff マニュアルページに変換します。Daruma では共通のビルド基盤には含めず、libzypp のマニュアルページ生成に必要な個別のビルドツールとして使用します。予定されている noarch RPM にはコマンドラインツール、Ruby gem の実装と仕様、マニュアルページ、ライセンスが含まれます。任意の変換機能と構文強調機能は別に扱います。元の gem アーカイブはソース RPM に保持し、インストール済み RubyGems キャッシュには重複して収録しません。

## Package status

**English:** 2.0.26-1 is an unpublished source-only preparation. The revised staging helper, native Ruby gem activation, HTML and manual-page rendering passed; the ordinary upstream regression suite is blocked by missing test providers. No binary RPM, signature, installation or clean-guest acceptance is claimed. [Native acceptance #397](https://github.com/Nijida-Studio/Daruma-Project/issues/397) remains open.

**Deutsch:** 2.0.26-1 ist eine unveröffentlichte Vorbereitung als Source-RPM. Der überarbeitete Staging-Helfer, die native Ruby-Gem-Aktivierung sowie HTML- und Handbuchseiten-Erzeugung waren erfolgreich; die regulären Upstream-Regressionstests sind durch fehlende Testabhängigkeiten blockiert. Es wird kein Binär-RPM, keine Signatur, Installation oder Abnahme in einer sauberen VM behauptet. [Native Abnahme #397](https://github.com/Nijida-Studio/Daruma-Project/issues/397) bleibt offen.

**日本語:** 2.0.26-1 は未公開で、ソース RPM の準備段階です。修正済みのステージング処理、ネイティブ Ruby での gem の有効化、HTML とマニュアルページの生成は成功しましたが、通常の upstream 回帰テストには未導入のテスト依存関係が必要です。バイナリ RPM、署名、インストール、クリーンなゲスト環境での受け入れ試験は未完了です。[ネイティブ環境の受け入れ試験 #397](https://github.com/Nijida-Studio/Daruma-Project/issues/397) は未完了です。

## Known errors

- **2027-01-01 · [2.0.26-1](knownerrors-2.0.26-1.md)** — Native staging and document conversion passed; regression-suite acceptance is blocked by missing test providers.
