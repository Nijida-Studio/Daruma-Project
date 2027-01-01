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

**English:** 2.0.26-6 is an unpublished source-only preparation. The complete original regression suite passed privately with native Ruby 4.1 and maintained test providers: 2,766 unit tests, 5,687 assertions, 58 Cucumber scenarios and 180 steps; zero failures, errors or skips. Earlier staged file, manpage and EN/DE/JA/all 35 locale checks remain valid for the unchanged runtime payload. The ordinary RPM build still requires packaged test providers. No signed or installed binary or clean-guest acceptance is claimed. [Native acceptance #397](https://github.com/Nijida-Studio/Daruma-Project/issues/397) and [provider work #444](https://github.com/Nijida-Studio/Daruma-Project/issues/444) remain open.

**Deutsch:** 2.0.26-6 ist eine unveröffentlichte Source-RPM-Vorbereitung. Die vollständige ursprüngliche Testsuite war mit nativem Ruby 4.1 und gepflegten Testprovidern in einer isolierten Umgebung erfolgreich: 2.766 Unit-Tests, 5.687 Assertions, 58 Cucumber-Szenarien und 180 Schritte; keine Fehler oder übersprungenen Tests. Für die unveränderte Laufzeit-Nutzlast gelten weiterhin die früheren Staging-Prüfungen von Paketdateien, Handbuchseite und EN/DE/JA beziehungsweise allen 35 Sprachressourcen. Der reguläre RPM-Bau benötigt noch die paketierten Testprovider. Es gibt keine signierten oder installierten Binärpakete und keine Abnahme in einer sauberen VM. [Native Abnahme #397](https://github.com/Nijida-Studio/Daruma-Project/issues/397) und [Testprovider #444](https://github.com/Nijida-Studio/Daruma-Project/issues/444) bleiben offen.

**日本語:** 2.0.26-6 は未公開のソース RPM 準備版です。ネイティブ Ruby 4.1 と保守されているテスト依存関係を使用した隔離環境で、元の回帰テストがすべて成功しました（2,766 ユニットテスト、5,687 アサーション、58 Cucumber シナリオ、180 ステップ、失敗・エラー・スキップなし）。変更されていない実行時ファイルについては、以前のパッケージマニフェスト、マニュアルページ、標準言語（英語・ドイツ語・日本語）および全35言語の検証結果が引き続き有効です。通常の RPM ビルドにはテスト依存パッケージが必要です。署名済み・インストール済みバイナリ RPM およびクリーンなゲスト環境での受け入れ試験は未完了です。[ネイティブ環境の受け入れ試験 #397](https://github.com/Nijida-Studio/Daruma-Project/issues/397) と [テスト依存関係 #444](https://github.com/Nijida-Studio/Daruma-Project/issues/444) は未完了です。

## Known errors

- **2027-01-01 · [2.0.26-1](knownerrors-2.0.26-1.md)** — Native staging and document conversion passed; regression-suite acceptance is blocked by missing test providers.

- **2027-01-01 · [2.0.26-2](knownerrors-2.0.26-2.md)** — Default and optional language partition verified in staging; ordinary full build still blocked by test providers.

- **2027-01-01 · [2.0.26-3](knownerrors-2.0.26-3.md)** — Canonical Ruby gem name confirmed; staged files remain identical to release 2; ordinary full build still blocked by test providers.

- **2027-01-01 · [2.0.26-4](knownerrors-2.0.26-4.md)** — Upstream Minitest 5.26 dependency backport verified; all original regression tests retained, provider gate still unresolved.

- **2027-01-01 · [2.0.26-5](knownerrors-2.0.26-5.md)** — Native Rake 13 test harness prepared; full regression remains blocked by 11 providers.

- **2027-01-01 · [2.0.26-6](knownerrors-2.0.26-6.md)** — Full original unit and feature suite passed in isolated native feasibility run; provider RPMs pending.
