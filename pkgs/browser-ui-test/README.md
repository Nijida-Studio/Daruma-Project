<p align="right"><a href="../README.md">Package database ↑</a></p>

# browser-ui-test

**[Package identity](../../docs/package-documentation.md#package-identity):** `browser-ui-test` · [upstream](https://github.com/GuillaumeGomez/browser-UI-test) · MIT · **Environment:** Other. [Package Epic #540](https://github.com/Nijida-Studio/Daruma-Project/issues/540) · [Work task #582](https://github.com/Nijida-Studio/Daruma-Project/issues/582).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="browser-ui-test.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
    <tr><td><a href="releases.md">Release history</a></td><td><a href="#deutsch">Deutsch</a></td></tr>
    <tr><td><a href="patches.md">Patches</a></td><td><a href="#日本語">日本語</a></td></tr>
    <tr><td><a href="#known-errors">Known errors /<br>Acceptance limits</a></td><td><a href="#package-status">Package status /<br>Paketstatus /<br>パッケージの状態</a></td></tr>
  </tbody>
</table>

<br clear="all">

## English

browser-ui-test tests browser interfaces through GOML scripts, including the Rust documentation GUI tests. Its private JavaScript modules use the separately packaged Puppeteer, not a second browser runtime or global npm installation. Specify a compatible native Chromium executable with `--executable-path`.

## Deutsch

browser-ui-test prüft Browseroberflächen mit GOML-Skripten, unter anderem die GUI-Tests der Rust-Dokumentation. Seine privaten JavaScript-Module verwenden das separat paketierte Puppeteer und keine zweite Browser-Laufzeit oder globale npm-Installation. Ein kompatibles natives Chromium wird mit `--executable-path` angegeben.

## 日本語

browser-ui-test は GOML スクリプトを使用してブラウザーのユーザーインターフェースをテストします。Rust ドキュメントの GUI テストでも使用されます。プライベート JavaScript モジュールは独立した Puppeteer パッケージを利用し、グローバル npm インストールやブラウザーの重複はありません。互換性のあるネイティブ Chromium の実行ファイルを `--executable-path` で指定します。

## Package status

**English:** 0.25.2-1 prepared. Five browser-independent original suites pass. Normal package build, signing, installation and actual browser integration are pending.

**Deutsch:** 0.25.2-1 vorbereitet. Fünf browserunabhängige Original-Testsuiten sind erfolgreich. Regulärer Paketbau, Signierung, Installation und tatsächliche Browser-Integration stehen aus.

**日本語:** 0.25.2-1 の準備が完了し、ブラウザーに依存しない五つの純正テストスイートが成功しました。正式なパッケージビルド、署名、インストール、実際のブラウザー統合は未実施です。

## Known errors

- **2027-01-02 · [0.25.2-1](knownerrors-0.25.2-1.md)** — Native Chromium integration and browser-dependent suites pending.
