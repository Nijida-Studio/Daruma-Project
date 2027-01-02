<p align="right"><a href="../README.md">Package database ↑</a></p>

# puppeteer

**[Package identity](../../docs/package-documentation.md#package-identity):** `puppeteer` · [upstream](https://pptr.dev/) · Apache-2.0, MIT, ISC, BSD-3-Clause, 0BSD · **Environment:** Other. [Package Epic #539](https://github.com/Nijida-Studio/Daruma-Project/issues/539) · [Work task #576](https://github.com/Nijida-Studio/Daruma-Project/issues/576).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="puppeteer.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

Puppeteer is a JavaScript API for controlling compatible browsers. Daruma supplies the release and exact private dependencies locked by Rust's documentation GUI test stack. The package supplies a command-line utility and a private module tree under `/opt/daruma.opt/puppeteer/node_modules`, not a global npm installation. No browser binaries are installed or downloaded by the RPM. Daruma disables branded Google Chrome channel discovery and Google Chrome for Testing downloads by policy. Use an explicit compatible Chromium executable via executablePath or PUPPETEER_EXECUTABLE_PATH.

## Deutsch

Puppeteer ist eine JavaScript-API zur Steuerung kompatibler Browser. Daruma liefert die Version und ihre exakt gebundenen privaten Abhängigkeiten für die GUI-Tests der Rust-Dokumentation. Das Paket enthält ein Kommandozeilenwerkzeug und einen privaten Modulbaum unter `/opt/daruma.opt/puppeteer/node_modules`, keine globale npm-Installation. Das RPM installiert oder lädt keine Browser-Binärdateien herunter. Daruma deaktiviert die Suche nach Google-Chrome-Kanälen und Downloads von Google Chrome for Testing als Produktentscheidung. Ein kompatibles Chromium muss über executablePath oder PUPPETEER_EXECUTABLE_PATH explizit angegeben werden.

## 日本語

Puppeteer は互換性のあるブラウザーを制御する JavaScript API です。Daruma は Rust ドキュメントの GUI テストで固定されたリリースと、その正確なプライベート依存関係を提供します。コマンドラインツールおよび `/opt/daruma.opt/puppeteer/node_modules` 内のプライベートモジュールツリーが含まれます。グローバル npm インストールではありません。この RPM はブラウザーのバイナリをインストールまたはダウンロードしません。Daruma の方針により Google Chrome のチャンネル検索および Google Chrome for Testing のダウンロードを無効にします。互換性のある Chromium の実行ファイルを executablePath または PUPPETEER_EXECUTABLE_PATH で指定してください。

## Package status

**English:** 25.7.0-2 candidate built locally; native browser integration is not accepted. Signing, installation and publication are pending.

**Deutsch:** Kandidat 25.7.0-2 lokal gebaut; native Browser-Integration ist noch nicht abgenommen. Signierung, Installation und Veröffentlichung stehen aus.

**日本語:** 25.7.0-2 の候補はローカルでビルド済みですが、ネイティブブラウザーとの統合は未検証です。署名、インストール、公開は未実施です。

## Known errors

- **2027-01-02 · [25.7.0-1](knownerrors-25.7.0-1.md)** — Original Google Chrome-specific test and actual browser-required acceptance remain outstanding.

- **2027-01-02 · [25.7.0-2](knownerrors-25.7.0-2.md)** — Daruma product-policy patch verified; actual Chromium integration still pending.
