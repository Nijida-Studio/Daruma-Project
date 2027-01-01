<p align="right"><a href="../README.md">Package database ↑</a></p>

# ruby-minitest

**[Package identity](../../docs/package-documentation.md#package-identity):** `ruby-minitest` · [upstream](https://github.com/minitest/minitest) · MIT · **Environment:** Other. [Package Epic #468](https://github.com/Nijida-Studio/Daruma-Project/issues/468) · [Work task #470](https://github.com/Nijida-Studio/Daruma-Project/issues/470).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="ruby-minitest.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

Minitest is a Ruby framework for unit tests, specifications, assertions, mocks and benchmarking. This RPM supplies Minitest 5 to projects that explicitly require that release series, including Asciidoctor's original test suite. It coexists with Minitest 6 supplied by native Daruma Ruby, without changing its default or CLI. Select the required version with a Bundler-resolved Gemfile or a separate gem environment: unbundled Minitest 5 autorun can discover plugins belonging to the other version. The noarch main RPM provides 18 library files, installed gem specification and license-bearing original README. `ruby-minitest-doc` supplies the original release history and design rationale. The upstream implementation and supplied documentation use English; no separate German/Japanese translation resources are supplied.

```ruby
# Gemfile
source 'https://rubygems.org'
gem 'minitest', '~> 5.26.0'
```

Resolve locally with `bundle lock --local` and run the project's tests through `bundle exec`.

## Deutsch

Minitest ist ein Ruby-Framework für Unit-Tests, Spezifikationen, Assertions, Mocks und Benchmarks. Dieses RPM stellt Minitest 5 für Projekte bereit, die diese Release-Reihe ausdrücklich benötigen, darunter die Originaltests von Asciidoctor. Es kann parallel zum nativen Daruma-Ruby mitgelieferten Minitest 6 installiert werden, ohne dessen Standardversion oder Kommando zu ändern. Die benötigte Version wird über ein mit Bundler aufgelöstes Gemfile oder eine getrennte Gem-Umgebung gewählt: Ein ungebündeltes Minitest-5-Autorun kann Plugins der anderen Version entdecken. Das noarch-Hauptpaket enthält 18 Bibliotheksdateien, die installierte Gem-Spezifikation und das ursprüngliche README mit Lizenz. `ruby-minitest-doc` enthält die ursprüngliche Release-Historie und Erläuterungen zum Softwareentwurf. Upstream-Implementierung und mitgelieferte Dokumentation verwenden Englisch; separate deutsche oder japanische Übersetzungen werden nicht mitgeliefert.

## 日本語

Minitest はユニットテスト、仕様テスト、アサーション、モック、ベンチマークのための Ruby フレームワークです。この RPM は、Asciidoctor の元のテストスイートなど、明示的に 5 系を必要とするプロジェクトに Minitest 5 を提供します。ネイティブ Daruma Ruby に同梱される Minitest 6 と共存し、既定バージョンやコマンドを変更しません。使用するバージョンは Bundler で解決した Gemfile または別の gem 環境で選択します。Bundler を介さない Minitest 5 の autorun は別バージョンのプラグインを検出することがあるためです。noarch のメイン RPM には 18 個のライブラリファイル、インストール済み gem 仕様、ライセンスを含む元の README が含まれます。`ruby-minitest-doc` には元のリリース履歴と設計の説明が含まれます。upstream の実装と付属文書は英語で、ドイツ語と日本語の独立した翻訳リソースは提供されていません。

## Package status

**English:** 5.26.2-1 completed its regular native DBS build. The original complete test target ran 456 tests, 1317 assertions, 0 failures/errors and 10 upstream “not yet” future-feature skips; all seven original files passed isolated. Native Minitest5/6 parallel activation and real tests verified. Both binary RPMs are locally signed, installed and verified; the source RPM is retained. Clean-guest acceptance and public release pending.

**Deutsch:** 5.26.2-1 wurde regulär mit dem nativen DBS gebaut. Der originale vollständige Testlauf erfasste 456 Tests, 1317 Assertions, 0 Fehler und 10 bereits bei Upstream als „not yet“ übersprungene Tests zukünftiger Funktionen; alle sieben Originaldateien bestanden auch einzeln. Die native parallele Aktivierung von Minitest 5 und 6 mit tatsächlichen Testläufen wurde bestätigt. Beide Binär-RPMs sind lokal signiert, installiert und verifiziert; das Source-RPM bleibt erhalten. Abnahme in einer sauberen VM und öffentliche Veröffentlichung stehen aus.

**日本語:** 5.26.2-1 はネイティブ DBS による通常のビルドを完了しました。upstream の元の完全なテストターゲットでは 456 件、1317 アサーション、失敗・エラーなし、将来の機能について upstream が「not yet」としているスキップ 10 件でした。元の 7 ファイルすべてが個別テストにも成功しました。Minitest 5 と 6 のネイティブ共存、バージョン選択、実際のテスト実行を検証済みです。2 個のバイナリ RPM はローカルで署名、インストール、検証済みです。ソース RPM は保管しています。クリーンなゲスト環境での受け入れ試験と一般公開も未完了です。

## Known errors

- **2027-01-01 · [5.26.2-1](knownerrors-5.26.2-1.md)** — Original full/isolated suites pass with 10 original future-feature skips; verified coexistence requires version-aware plugin selection. Signed local installation and dual-version functional tests verified; clean-guest acceptance pending.
