<p align="right"><a href="../README.md">Package database ↑</a></p>

# depot_tools

**[Package identity](../../docs/package-documentation.md#package-identity):** depot_tools · [upstream](https://chromium.googlesource.com/chromium/tools/depot_tools/) · BSD-3-Clause, MIT, Apache-2.0 · **Environment:** Other. [Package Epic #623](https://github.com/Nijida-Studio/Daruma-Project/issues/623) · [Work task #626](https://github.com/Nijida-Studio/Daruma-Project/issues/626).

<table align="right">
  <thead><tr><th>Package files</th><th>Contents</th></tr></thead>
  <tbody>
    <tr><td><a href="depot_tools.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
    <tr><td><a href="releases.md">Release history</a></td><td><a href="#deutsch">Deutsch</a></td></tr>
    <tr><td><a href="patches.md">Patches</a></td><td><a href="#日本語">日本語</a></td></tr>
    <tr><td><a href="#known-errors">Known errors /<br>Acceptance limits</a></td><td><a href="#package-status">Package status /<br>Paketstatus /<br>パッケージの状態</a></td></tr>
  </tbody>
</table>

<br clear="all">

## English

depot_tools provides Chromium project checkout tools, notably gclient and fetch. Daruma supplies a fixed authenticated source revision using the native packaged Python interpreter; RPM ownership replaces background self-updates and automatic virtual Python bootstrap. This checkout tooling is distinct from Chromium itself.

## Deutsch

depot_tools stellt Werkzeuge für Chromium-Quellcode-Checkouts bereit, insbesondere gclient und fetch. Daruma liefert eine feste authentifizierte Quellcode-Revision mit dem eigenen paketierten Python-Interpreter; automatische Selbstaktualisierung und auf eigene Faust nachgeladene Python-Umgebungen entfallen. Die Checkout-Werkzeuge sind nicht der Chromium-Browser selbst.

## 日本語

depot_tools は Chromium プロジェクトのソースチェックアウト用ツール、特に gclient と fetch を提供します。Daruma は認証済みの固定リビジョンをネイティブのパッケージ化された Python で実行します。バックグラウンドの自動更新や仮想 Python の自動取得は行いません。このツールは Chromium ブラウザーそのものではありません。

## Package status

**English:** 2026.12.30-1 source-only candidate built; 890 original tests pass and 4 upstream skips. Signed, installed and verified on Sallah. Actual CIPD/GCS transfer and Chromium checkout and browser acceptance remain separate.

**Deutsch:** Kandidat 2026.12.30-1 lokal gebaut; 890 Originaltests bestanden, 4 upstream übersprungen. Signiert, installiert und auf Sallah verifiziert. Tatsächlicher CIPD/GCS-Transfer, Chromium-Checkout und Browserabnahme bleiben getrennt.

**日本語:** 2026.12.30-1 の候補はローカルでビルド済みです。純正テスト890件成功、4件スキップ。署名・インストール・検証済みです。実際の CIPD/GCS 転送と Chromium チェックアウトおよびブラウザーの検証は未実施です。

## Known errors

- **2027-01-02 · [2026.12.30-1](knownerrors-2026.12.30-1.md)** — Native Python 3.15 portability; real cloud dependency and Chromium acceptance limits.
