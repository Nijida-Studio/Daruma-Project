<p align="right"><a href="../README.md">Package database ↑</a></p>

# nodejs

**[Package identity](../../docs/package-documentation.md#package-identity):** `nodejs` · [upstream](https://nodejs.org/) · MIT AND BSD-2-Clause AND BSD-3-Clause AND Apache-2.0 AND ISC · **Environment:** Other. [Package Epic #528](https://github.com/Nijida-Studio/Daruma-Project/issues/528) · [Work task #531](https://github.com/Nijida-Studio/Daruma-Project/issues/531).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="nodejs.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

Node.js runs JavaScript programs, command-line tools and network services. Run `node -p "process.version"` to check the runtime. Daruma uses system ICU for internationalization, including English, German and Japanese. The runtime includes Temporal. Install `nodejs-npm` for npm, npx and their help, `nodejs-devel` for native addon headers, `nodejs-debug` for the dSYM and debugger helpers, and `nodejs-debugsrc` for matching sources.

## Deutsch

Node.js führt JavaScript-Programme, Kommandozeilenwerkzeuge und Netzwerkdienste aus. Mit `node -p "process.version"` lässt sich die Version prüfen. Daruma nutzt die System-ICU unter anderem für Englisch, Deutsch und Japanisch. Die Laufzeit enthält Temporal. `nodejs-npm` liefert npm, npx und ihre Hilfe, `nodejs-devel` die Header für native Erweiterungen, `nodejs-debug` das dSYM und Debugger-Hilfen und `nodejs-debugsrc` die dazugehörigen Quelldateien.

## 日本語

Node.js は JavaScript プログラム、コマンドラインツール、ネットワークサービスを実行します。`node -p "process.version"` でバージョンを確認できます。Daruma は英語、ドイツ語、日本語などの国際化にシステムの ICU を使用します。ランタイムには Temporal が含まれます。`nodejs-npm` は npm、npx とヘルプを、`nodejs-devel` はネイティブアドオン用のヘッダーを、`nodejs-debug` は dSYM とデバッガー用ツールを、`nodejs-debugsrc` は対応するソースを提供します。

## Package status

**English:** The local Stage 6 build and full test suite passed. All five signed binary RPMs are installed and verified on Sallah. Clean-guest acceptance and publication are pending.

**Deutsch:** Der lokale Stage-6-Build und die vollständige Testsuite waren erfolgreich. Alle fünf signierten Binär-RPMs sind auf Sallah installiert und verifiziert. Abnahme im frischen Gastsystem und Veröffentlichung stehen aus.

**日本語:** ローカル環境で Stage 6 のビルドと全テストが成功しました。署名済みの5つのバイナリRPMは Sallah にインストールされ、検証済みです。新規ゲスト環境での検証と公開は未実施です。

## Known errors

- **2027-01-01 · [26.15.1-2](knownerrors-26.15.1-2.md)** — Watcher timing and test-directory constraints on the build host.
