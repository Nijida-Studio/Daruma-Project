<p align="right"><a href="../README.md">Package database ↑</a></p>

# ruby-bacon

**[Package identity](../../docs/package-documentation.md#package-identity):** `ruby-bacon` · [upstream](https://github.com/chneukirchen/bacon) · MIT · **Environment:** Other. [Package Epic #490](https://github.com/Nijida-Studio/Daruma-Project/issues/490) · [Work task #492](https://github.com/Nijida-Studio/Daruma-Project/issues/492).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="ruby-bacon.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

Bacon is a lightweight specification framework for Ruby. It provides assertions, shared contexts, a command-line runner and optional Autotest integration. Daruma supplies it as a package-specific test provider for Temple, not part of the build base. It declares no runtime gem dependencies beyond Ruby. The main RPM contains the library, native Ruby executable wrapper, gem specification and license; `ruby-bacon-doc` contains the original documentation. English is the source language; no separate German/Japanese translations are supplied.

## Deutsch

Bacon ist ein schlankes Spezifikations- und Testframework für Ruby. Es bietet Assertions, gemeinsame Kontexte, einen Kommandozeilen-Teststarter und optionale Autotest-Integration. Daruma stellt es als paketspezifischen Testanbieter für Temple bereit, nicht als Bestandteil der allgemeinen Buildbasis. Es benötigt keine weiteren Laufzeit-Gems neben Ruby. Das Haupt-RPM enthält die Bibliothek, den nativen Ruby-Launcher, die Gem-Spezifikation und die Lizenz; `ruby-bacon-doc` enthält die ursprüngliche Dokumentation. Englisch ist die Quellsprache; separate deutsche oder japanische Übersetzungen sind nicht verfügbar.

## 日本語

Bacon は Ruby 用の軽量な仕様・テストフレームワークです。アサーション、共有コンテキスト、コマンドラインのテスト実行機能、任意の Autotest 連携機能を提供します。Daruma では共通のビルド基盤に含めず、Temple の個別テスト依存関係として提供します。Ruby 以外の実行時 gem 依存関係はありません。メイン RPM にはライブラリ、ネイティブ Ruby ランチャー、gem 仕様、ライセンスが含まれ、`ruby-bacon-doc` には元の文書が含まれます。原文は英語で、独立したドイツ語・日本語訳は提供されていません。

## Package status

**English:** 1.2.0-1 completed the regular native DBS build and original CI suite (50 tests, 408 assertions, no failures or errors). A staged and separately extracted CLI consumer passed. Both binary RPMs are locally signed, installed and verified; the source RPM is digest-verified. Clean-guest acceptance and public release remain pending.

**Deutsch:** 1.2.0-1 wurde regulär mit dem nativen DBS gebaut und bestand die Originaltests vollständig (50 Tests, 408 Assertions, keine Fehler). Ein CLI-Test aus dem Stagingbereich sowie aus dem separat entpackten RPM wurde bestanden. Beide Binär-RPMs sind lokal signiert, installiert und verifiziert; die Digests des Source-RPMs sind geprüft. VM-Abnahme und öffentliche Veröffentlichung stehen aus.

**日本語:** 1.2.0-1 はネイティブ DBS による通常のビルドと upstream の元の CI テストスイート（50 件、408 アサーション、失敗・エラーなし）を完了しました。ステージングおよび別途展開した RPM の CLI テストも成功しました。2 個のバイナリ RPM はローカルで署名・インストール・検証済みです。ソース RPM のダイジェストも検証済みです。クリーンなゲスト環境での受け入れ試験と一般公開は未完了です。

## Known errors

- **2027-01-01 · [1.2.0-1](knownerrors-1.2.0-1.md)** — Original CI and separate extracted CLI pass; local signed installation verified; clean-guest acceptance pending.
