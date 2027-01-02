<p align="right"><a href="../README.md">Package database ↑</a></p>

# yarn

**[Package identity](../../docs/package-documentation.md#package-identity):** `yarn` · [upstream](https://classic.yarnpkg.com/) · BSD-2-Clause and bundled-library licenses · **Environment:** Other. [Package Epic #538](https://github.com/Nijida-Studio/Daruma-Project/issues/538) · [Work task #551](https://github.com/Nijida-Studio/Daruma-Project/issues/551).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="yarn.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

Yarn Classic is a JavaScript package manager. Daruma supplies the official 1.x distribution for reproducible builds using existing version 1 lockfiles, including the Rust GUI test dependency graph. This upstream line is frozen; it is not the maintained Yarn 4 line. Both `yarn` and `yarnpkg` use the native Daruma Node.js runtime. No browser binaries or project dependencies are installed by this RPM.

## Deutsch

Yarn Classic ist ein JavaScript-Paketmanager. Daruma liefert die offizielle 1.x-Distribution für reproduzierbare Builds mit vorhandenen Lockdateien der Version 1, darunter die Abhängigkeiten der Rust-GUI-Tests. Dieser Upstream-Zweig ist eingefroren; es handelt sich nicht um den gepflegten Yarn-4-Zweig. `yarn` und `yarnpkg` verwenden die native Daruma-Node.js-Laufzeit. Das RPM installiert keine Browser-Binärdateien oder Projektabhängigkeiten.

## 日本語

Yarn Classic は JavaScript のパッケージマネージャーです。Daruma は、Rust GUI テストの依存関係など、既存のバージョン 1 のロックファイルを用いた再現可能なビルド向けに、公式 1.x 配布物を提供します。このアップストリーム系列の開発は凍結されており、保守されている Yarn 4 系列ではありません。`yarn` と `yarnpkg` は Daruma のネイティブ Node.js ランタイムを使用します。この RPM はブラウザーのバイナリやプロジェクトの依存パッケージをインストールしません。

## Package status

**English:** 1.22.22-1 built and verified locally; signed and installed locally; clean-guest acceptance and publication are pending.

**Deutsch:** 1.22.22-1 wurde lokal gebaut und verifiziert; Signiert, lokal installiert und verifiziert; Abnahme im sauberen Gast und Veröffentlichung stehen aus.

**日本語:** 1.22.22-1 はローカルでビルド・検証済みです。署名・ローカルインストール済みです。クリーンなゲスト環境での検証と公開は未実施です。

## Known errors

- **2027-01-02 · [1.22.22-1](knownerrors-1.22.22-1.md)** — Frozen Classic compatibility provider; historical test-harness limitations documented.
