<p align="right"><a href="../README.md">Package database ↑</a></p>

# ruby-hoe

**[Package identity](../../docs/package-documentation.md#package-identity):** `ruby-hoe` · [upstream](https://github.com/seattlerb/hoe) · MIT · **Environment:** Other. [Package Epic #461](https://github.com/Nijida-Studio/Daruma-Project/issues/461) · [Work task #463](https://github.com/Nijida-Studio/Daruma-Project/issues/463).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="ruby-hoe.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

Hoe is a pure Ruby helper for Rake and RubyGems project build, test and packaging tasks. Its `sow` command creates a new project from upstream templates. Daruma uses Hoe as a package-specific test/build provider for Minitest, not as a component of the general build base. The noarch main RPM includes the library, native `sow` wrapper and upstream executable, seven ordinary templates and their functional hidden `.autotest.erb` template, gemspec and license-bearing original README. `ruby-hoe-doc` supplies the original PDF manual and release history. The upstream gem requires Rake 13.x, supplied by Daruma Ruby 4.1. English is the upstream source language; no separate German/Japanese translation resources are supplied.

```sh
sow --help
```

Run `sow project_name` only in a directory where you want it to create a new project; it also initializes the user's Hoe template directory when absent.

## Deutsch

Hoe ist ein vollständig in Ruby geschriebener Helfer für Build-, Test- und Paketierungsaufgaben mit Rake und RubyGems. Sein Kommando `sow` erzeugt ein neues Projekt aus Upstream-Vorlagen. Daruma verwendet Hoe als paketspezifischen Test-/Buildprovider für Minitest, nicht als Bestandteil der allgemeinen Buildbasis. Das noarch-Hauptpaket enthält die Bibliothek, den nativen `sow`-Wrapper und das Originalprogramm, sieben gewöhnliche Vorlagen samt funktionaler versteckter `.autotest.erb`-Vorlage, die Gem-Spezifikation und das ursprüngliche README mit Lizenz. `ruby-hoe-doc` enthält das ursprüngliche PDF-Handbuch und die Release-Historie. Das Upstream-Gem benötigt Rake 13.x, bereitgestellt vom nativen Daruma-Ruby 4.1. Englisch ist die Upstream-Quellsprache; separate deutsche oder japanische Übersetzungen werden nicht mitgeliefert.

## 日本語

Hoe は Rake と RubyGems によるプロジェクトのビルド、テスト、パッケージ化を支援する純粋な Ruby ツールです。`sow` コマンドは upstream のテンプレートから新しいプロジェクトを生成します。Daruma では共通のビルド基盤に含めず、Minitest の個別テスト・ビルド依存関係として使用します。noarch のメイン RPM にはライブラリ、ネイティブ `sow` ラッパーと元の実行ファイル、7 個の通常テンプレートと機能を持つ隠しテンプレート `.autotest.erb`、gem 仕様、ライセンスを含む元の README が含まれます。`ruby-hoe-doc` には元の PDF マニュアルとリリース履歴が含まれます。upstream の gem は Rake 13.x に依存し、ネイティブ Daruma Ruby 4.1 が提供します。upstream のソース言語は英語で、ドイツ語と日本語の独立した翻訳リソースは提供されていません。

## Package status

**English:** 4.7.2-1 completed its regular native DBS build. The original upstream `rake test` passed 38 tests, 140 assertions without failure/error/skip; all five original files also passed `rake test:isolated`. Staged and extracted native `sow` project generation verified. Both binary RPMs are locally signed, installed and verified; the source RPM is retained. Clean-guest acceptance and public release pending.

**Deutsch:** 4.7.2-1 wurde regulär mit dem nativen DBS gebaut. Der originale Upstream-Test `rake test` bestand 38 Tests und 140 Assertions ohne Fehler oder ausgelassene Tests; `rake test:isolated` prüfte alle fünf Originaldateien erfolgreich. Die native `sow`-Projektgenerierung wurde im Staging und aus dem entpackten Haupt-RPM bestätigt. Beide Binär-RPMs sind lokal signiert, installiert und verifiziert; das Source-RPM bleibt erhalten. Abnahme in einer sauberen VM und öffentliche Veröffentlichung stehen aus.

**日本語:** 4.7.2-1 はネイティブ DBS による通常のビルドを完了しました。upstream の元の `rake test` は 38 件、140 アサーション、失敗・エラー・スキップなしで成功し、`rake test:isolated` でも元の 5 ファイルすべてが成功しました。ステージングと展開済みメイン RPM のネイティブ `sow` によるプロジェクト生成を検証済みです。2 個のバイナリ RPM はローカルで署名、インストール、検証済みです。ソース RPM は保管しています。クリーンなゲスト環境での受け入れ試験と一般公開も未完了です。

## Known errors

- **2027-01-01 · [4.7.2-1](knownerrors-4.7.2-1.md)** — Original full and isolated test suites plus native project generation pass; signed local installation verified; clean-guest acceptance pending.
