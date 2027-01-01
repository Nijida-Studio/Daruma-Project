<p align="right"><a href="../README.md">Package database ↑</a></p>

# ruby

**[Package identity](../../docs/package-documentation.md#package-identity):** `ruby` · [upstream](https://www.ruby-lang.org/) · Ruby OR BSD-2-Clause · **Environment:** Other. [Package Epic #435](https://github.com/Nijida-Studio/Daruma-Project/issues/435) · [Work task #438](https://github.com/Nijida-Studio/Daruma-Project/issues/438).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="ruby.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

Ruby is a general-purpose language with a native interpreter, standard libraries, RubyGems, Bundler, YJIT and ZJIT. It is an optional language environment and package-specific build or test provider (for example Asciidoctor), not a direct dependency of the common Build Base System. Its independent `/opt/daruma.opt/ruby` prefix and ten public Daruma tool links are retained.

```sh
ruby -e 'puts "Hello, Daruma!"'
gem list
```

The main RPM includes the interpreter, shared library, ordinary tools and bundled gems. `ruby-devel` provides headers and native build metadata, `ruby-static-devel` the optional static interpreter archive, `ruby-doc` the manual pages and ri reference data, and `ruby-debug` and `ruby-debugsrc` matching debug symbols and C/Rust sources. The common RubyGems cache directory belongs to Ruby, but its redundant installer archives are not packaged. Existing upstream English and Japanese bundled documentation is retained; English is the runtime fallback. Neither an invented German translation nor an empty language package is shipped.

## Deutsch

Ruby ist eine universelle Programmiersprache mit nativem Interpreter, Standardbibliotheken, RubyGems, Bundler, YJIT und ZJIT. Es ist eine optionale Sprachumgebung und ein paketspezifisches Bau- oder Testwerkzeug (beispielsweise für Asciidoctor), keine direkte Abhängigkeit des gemeinsamen Build Base System. Der eigenständige Installationspfad `/opt/daruma.opt/ruby` und die zehn öffentlichen Daruma-Werkzeuglinks bleiben erhalten.

```sh
ruby -e 'puts "Hallo, Daruma!"'
gem list
```

Das Hauptpaket enthält Interpreter, dynamische Bibliothek, übliche Werkzeuge und mitgelieferte Gems. `ruby-devel` liefert Header und native Build-Metadaten, `ruby-static-devel` das optionale statische Interpreterarchiv, `ruby-doc` Manpages und ri-Referenzdaten sowie `ruby-debug` und `ruby-debugsrc` passende Debugsymbole und C-/Rust-Quellen. Das gemeinsame RubyGems-Cache-Verzeichnis gehört Ruby, redundante Installationsarchive werden nicht paketiert. Vorhandene englische und japanische Upstream-Dokumentation bleibt erhalten; Englisch ist die Laufzeit-Fallbacksprache. Es werden weder künstliche deutsche Übersetzungen noch ein leeres Sprachpaket erzeugt.

## 日本語

Ruby はネイティブインタープリタ、標準ライブラリ、RubyGems、Bundler、YJIT、ZJIT を備える汎用プログラミング言語です。任意の言語環境およびパッケージ固有のビルド・テストツール（例：Asciidoctor）であり、共通 Build Base System の直接の依存関係ではありません。独立したインストール先 `/opt/daruma.opt/ruby` と Daruma の公開ツールリンク 10 個を維持します。

```sh
ruby -e 'puts "こんにちは、Daruma！"'
gem list
```

メイン RPM にはインタープリタ、共有ライブラリ、通常のツール、同梱 Gem が含まれます。`ruby-devel` はヘッダーとビルドメタデータ、`ruby-static-devel` は任意の静的アーカイブ、`ruby-doc` はマニュアルページと ri リファレンス、`ruby-debug` と `ruby-debugsrc` は対応するデバッグシンボルと C/Rust ソースを提供します。共通 RubyGems キャッシュディレクトリは Ruby が所有しますが、重複するインストーラアーカイブは同梱しません。既存の英語・日本語の上流ドキュメントを維持し、実行時は英語をフォールバックとして使用します。存在しないドイツ語翻訳や空の言語パッケージは作成しません。

## Package status

**English:** 4.1.0-1 remains installed under the historical name. The 4.1.0-2 migration candidate is being built; no local acceptance or publication is claimed.

**Deutsch:** 4.1.0-1 bleibt unter dem historischen Namen installiert. Der Migrationskandidat 4.1.0-2 wird gebaut; lokale Abnahme und Veröffentlichung sind nicht bestätigt.

**日本語:** 4.1.0-1 は従来名でインストール済みです。移行候補 4.1.0-2 はビルド中であり、ローカル受入れ・公開は未確認です。

## Known errors

- **2027-01-01 · [4.1.0-2](knownerrors-4.1.0-2.md)** — Initial candidate rejected for inherited embedding metadata defect; corrected build in progress.
