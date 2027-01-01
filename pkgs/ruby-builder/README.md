<p align="right"><a href="../README.md">Package database ↑</a></p>

# ruby-builder

**[Package identity](../../docs/package-documentation.md#package-identity):** `ruby-builder` · [upstream](https://github.com/rails/builder) · MIT · **Environment:** Other. [Package Epic #447](https://github.com/Nijida-Studio/Daruma-Project/issues/447) · [Work task #449](https://github.com/Nijida-Studio/Daruma-Project/issues/449).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="ruby-builder.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

Builder is a pure Ruby library for creating structured XML markup and XML output events. It handles nested elements, attributes and escaping and declares no runtime gem dependencies. Daruma supplies it as a package-specific dependency of Cucumber, not a component of the general build base. The noarch main RPM provides six Ruby library files, the installed gem specification and license; the optional `ruby-builder-doc` provides the original README, changelog and historical release notes. The upstream implementation and supplied documentation use English; no separate German/Japanese translations are available to package.

```ruby
require 'builder'
xml = Builder::XmlMarkup.new
xml.root { xml.item('A & B') }
puts xml.target!
```

This produces `<root><item>A &amp; B</item></root>`.

## Deutsch

Builder ist eine vollständig in Ruby geschriebene Bibliothek zur Erzeugung strukturierter XML-Auszeichnung und XML-Ausgabeereignisse. Sie verarbeitet verschachtelte Elemente, Attribute und maskierte Sonderzeichen und benötigt keine zusätzlichen Laufzeit-Gems. Daruma stellt sie als paketspezifische Abhängigkeit von Cucumber bereit, nicht als Bestandteil der allgemeinen Buildbasis. Das noarch-Hauptpaket enthält sechs Ruby-Bibliotheksdateien, die installierte Gem-Spezifikation und die Lizenz; `ruby-builder-doc` enthält optional das ursprüngliche README, die Änderungsliste und historische Release-Notizen. Upstream-Implementierung und mitgelieferte Dokumentation verwenden Englisch; separate deutsche oder japanische Übersetzungen sind nicht verfügbar.

## 日本語

Builder は構造化された XML マークアップと XML 出力イベントを生成する純粋な Ruby ライブラリです。入れ子の要素、属性、特殊文字のエスケープを処理し、実行時に追加の gem を必要としません。Daruma では共通のビルド基盤に含めず、Cucumber の個別依存関係として提供します。noarch のメイン RPM には 6 個の Ruby ライブラリファイル、インストール済み gem 仕様、ライセンスが含まれます。任意の `ruby-builder-doc` には元の README、変更履歴、過去のリリースノートが含まれます。upstream の実装と付属文書は英語で、パッケージ化できる独立したドイツ語・日本語翻訳はありません。

## Package status

**English:** 3.3.0-1 completed the regular native DBS build and original upstream suite (96 tests, 185 assertions, no failures/errors/skips), with verified extracted native XML generation. Two binary RPMs and one SRPM are prepared and digest-verified but unsigned and not yet installed. Clean-guest acceptance and public release are pending.

**Deutsch:** 3.3.0-1 wurde regulär mit dem nativen DBS gebaut und bestand die Originaltests vollständig (96 Tests, 185 Assertions, keine Fehler oder übersprungenen Tests). Die native XML-Erzeugung aus dem entpackten Haupt-RPM wurde bestätigt. Zwei Binär-RPMs und ein Source-RPM wurden erstellt und auf Prüfsummen geprüft, aber noch nicht signiert oder installiert. Abnahme in einer sauberen VM und öffentliche Veröffentlichung stehen aus.

**日本語:** 3.3.0-1 はネイティブ DBS による通常のビルドと upstream の元のテストスイート（96 件、185 アサーション、失敗・エラー・スキップなし）を完了しました。展開したメイン RPM でネイティブ XML 生成を検証済みです。2 個のバイナリ RPM と 1 個のソース RPM は作成済みでダイジェストを検証しましたが、署名とインストールは未完了です。クリーンなゲスト環境での受け入れ試験と一般公開も未完了です。

## Known errors

- **2027-01-01 · [3.3.0-1](knownerrors-3.3.0-1.md)** — Original tests and native extracted XML consumer pass; signing, local installation and clean-guest acceptance pending.
