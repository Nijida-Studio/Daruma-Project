<p align="right"><a href="../README.md">Package database ↑</a></p>

# ruby-asciidoctor

**[Package identity](../../docs/package-documentation.md#package-identity):** `ruby-asciidoctor` · [upstream](https://asciidoctor.org/) · MIT · **Environment:** Other. [Package Epic #424](https://github.com/Nijida-Studio/Daruma-Project/issues/424) · [Work task #446](https://github.com/Nijida-Studio/Daruma-Project/issues/446).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="ruby-asciidoctor.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

Asciidoctor is a pure Ruby processor for AsciiDoc documents. It converts source text into HTML, DocBook and roff manual pages. Daruma uses it as a package-specific build tool for libzypp's manual pages, not as a common build-base component. The proposed `ruby-asciidoctor` noarch RPM includes the unchanged `asciidoctor` CLI, Ruby gem implementation and specification, manual page and license. Optional converters and syntax highlighters remain separate. English, German and Japanese document-label resources and README translations are included in the main RPM; `ruby-asciidoctor-lang` contains other available upstream translations. The original source gem is retained in the source RPM, not duplicated in the installed RubyGems cache.

```sh
asciidoctor guide.adoc
asciidoctor -b manpage -d manpage example.1.adoc
```

## Deutsch

Asciidoctor ist ein in Ruby geschriebener Prozessor für AsciiDoc-Dokumente. Er wandelt Quelltext in HTML, DocBook und roff-Handbuchseiten um. Daruma verwendet ihn als paketspezifisches Buildwerkzeug für die Handbuchseiten von libzypp, nicht als Bestandteil der allgemeinen Buildbasis. Das vorgesehene noarch-RPM `ruby-asciidoctor` enthält die unveränderte Kommandozeile `asciidoctor`, die Ruby-Gem-Implementierung mit Spezifikation, die Handbuchseite und die Lizenz. Optionale Konverter und Syntaxhervorhebungen bleiben getrennt. Englische, deutsche und japanische Beschriftungen und README-Übersetzungen gehören ins Hauptpaket; `ruby-asciidoctor-lang` enthält weitere verfügbare Upstream-Übersetzungen. Das ursprüngliche Quell-Gem bleibt im Source-RPM erhalten, ohne als redundantes Installationsarchiv im RubyGems-Cache mitgeliefert zu werden.

## 日本語

Asciidoctor は Ruby で実装された AsciiDoc 文書処理ツールです。ソーステキストを HTML、DocBook、roff マニュアルページに変換します。Daruma では共通のビルド基盤には含めず、libzypp のマニュアルページ生成に必要な個別のビルドツールとして使用します。予定されている noarch RPM `ruby-asciidoctor` には従来どおりのコマンドラインツール `asciidoctor`、Ruby gem の実装と仕様、マニュアルページ、ライセンスが含まれます。任意の変換機能と構文強調機能は別に扱います。英語・ドイツ語・日本語の文書ラベルと README 翻訳は本体 RPM に収録し、その他の upstream 翻訳は `ruby-asciidoctor-lang` に分離します。元の gem アーカイブはソース RPM に保持し、インストール済み RubyGems キャッシュには重複して収録しません。

## Package status

**English:** 2.0.26-5 is an unpublished source-only preparation with the Minitest 5.26 backport and a Rake 13 test-only backport adapted for native 13.4.2. Both patches apply exactly; Rake activation was verified in an isolated offline bundle. Release 3 exact package manifests, native Ruby activation, manual-page rendering, default EN/DE/JA and all 35 upstream locale-label resources passed staged verification; the ordinary upstream regression suite is blocked by missing test providers. No binary RPM, signature, installation or clean-guest acceptance is claimed. [Native acceptance #397](https://github.com/Nijida-Studio/Daruma-Project/issues/397) remains open.

**Deutsch:** 2.0.26-5 ist eine unveröffentlichte Vorbereitung als Source-RPM mit dem Minitest-5.26-Backport und einem Testabhängigkeits-Backport für das native Rake 13.4.2. Beide Patches lassen sich exakt anwenden; die Rake-Aktivierung wurde in einem isolierten Offline-Bundle verifiziert. In Release 3 waren exakte Paketmanifeste, native Ruby-Gem-Aktivierung, Handbuchseiten-Erzeugung, die Standardsprachen EN/DE/JA und alle 35 Upstream-Sprachbeschriftungen im Staging erfolgreich; die regulären Upstream-Regressionstests sind durch fehlende Testabhängigkeiten blockiert. Es wird kein Binär-RPM, keine Signatur, Installation oder Abnahme in einer sauberen VM behauptet. [Native Abnahme #397](https://github.com/Nijida-Studio/Daruma-Project/issues/397) bleibt offen.

**日本語:** 2.0.26-5 は Minitest 5.26 のバックポートとネイティブ Rake 13.4.2 向けのテスト依存関係の変更を含む未公開のソース RPM 準備版です。両方のパッチを正確に適用し、隔離されたオフラインの bundle で Rake の有効化を確認しました。リリース3では、正確なパッケージマニフェスト、ネイティブ Ruby での gem の有効化、マニュアルページの生成、標準言語（英語・ドイツ語・日本語）と upstream の全35言語のラベルのステージング検証は成功しましたが、通常の upstream 回帰テストには未導入のテスト依存関係が必要です。バイナリ RPM、署名、インストール、クリーンなゲスト環境での受け入れ試験は未完了です。[ネイティブ環境の受け入れ試験 #397](https://github.com/Nijida-Studio/Daruma-Project/issues/397) は未完了です。

## Known errors

- **2027-01-01 · [2.0.26-1](knownerrors-2.0.26-1.md)** — Native staging and document conversion passed; regression-suite acceptance is blocked by missing test providers.

- **2027-01-01 · [2.0.26-2](knownerrors-2.0.26-2.md)** — Default and optional language partition verified in staging; ordinary full build still blocked by test providers.

- **2027-01-01 · [2.0.26-3](knownerrors-2.0.26-3.md)** — Canonical Ruby gem name confirmed; staged files remain identical to release 2; ordinary full build still blocked by test providers.

- **2027-01-01 · [2.0.26-4](knownerrors-2.0.26-4.md)** — Upstream Minitest 5.26 dependency backport verified; all original regression tests retained, provider gate still unresolved.

- **2027-01-01 · [2.0.26-5](knownerrors-2.0.26-5.md)** — Native Rake 13 test harness prepared; full regression remains blocked by 11 providers.
