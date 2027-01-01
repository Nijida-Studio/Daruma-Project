<p align="right"><a href="../README.md">Package database ↑</a></p>

# python

**[Package identity](../../docs/package-documentation.md#package-identity):** `python` · [upstream](https://www.python.org/) · Python-2.0 · **Environment:** Build Base System. [Package Epic #417](https://github.com/Nijida-Studio/Daruma-Project/issues/417) · [Work task #420](https://github.com/Nijida-Studio/Daruma-Project/issues/420).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="python.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

Python (CPython) is a general-purpose programming language and native interpreter, with a large standard library, virtual environments, bundled pip and an experimental LLVM 21-built JIT. Daruma uses it for native build systems and scripting, including RPM's Python bindings. The common Build Base System requires the interpreter; extension development files are selected when needed. The interpreter retains its independent `/opt/daruma.opt/python` prefix so it does not replace Apple's or other Python installations.

```sh
/opt/daruma.opt/python/bin/python3 -c 'print("Hello, Daruma!")'
```

The main RPM includes the interpreter, shared library, standard library and its ordinary CLI entry points. `python-devel` provides headers and native build metadata, `python-static-devel` the static archive, `python-doc` the upstream manual pages, and `python-debug` and `python-debugsrc` the corresponding Mach-O debug symbols and C sources. `python-tkinter` and `python-idle` are optional graphical components, not common base runtime dependencies. The static interpreter archive can be linked with native shared providers; a wholly static macOS executable is not promised.

## Deutsch

Python (CPython) ist eine universelle Programmiersprache mit nativem Interpreter, umfangreicher Standardbibliothek, virtuellen Umgebungen, mitgeliefertem pip und experimentellem, mit LLVM 21 gebautem JIT. Daruma verwendet Python für native Bausysteme und Skripte, unter anderem für die Python-Bindings von RPM. Das gemeinsame Build Base System benötigt den Interpreter; Entwicklungsdateien für Erweiterungen werden nach Bedarf ausgewählt. Der eigenständige Installationspfad `/opt/daruma.opt/python` bleibt bestehen und ersetzt keine Apple- oder anderen Python-Installationen.

```sh
/opt/daruma.opt/python/bin/python3 -c 'print("Hallo, Daruma!")'
```

Das Hauptpaket enthält Interpreter, dynamische Bibliothek, Standardbibliothek und deren übliche Kommandozeilenprogramme. `python-devel` liefert Header und native Build-Metadaten, `python-static-devel` das statische Archiv, `python-doc` die Upstream-Manpages und `python-debug` sowie `python-debugsrc` die passenden Mach-O-Debugsymbole und C-Quellen. `python-tkinter` und `python-idle` sind optionale grafische Komponenten, keine Laufzeitabhängigkeiten der gemeinsamen Basis. Das statische Interpreterarchiv kann mit den nativen dynamischen Bibliotheken gelinkt werden; eine vollständig statische macOS-Anwendung wird nicht zugesichert.

## 日本語

Python（CPython）は、豊富な標準ライブラリ、仮想環境、同梱の pip、LLVM 21 でビルドした実験的 JIT を備える汎用プログラミング言語・ネイティブインタープリタです。Daruma では RPM の Python バインディングなど、ネイティブビルドシステムやスクリプトに使用します。共通の Build Base System にはインタープリタが必要で、拡張モジュールの開発用ファイルは必要に応じて選択します。独立したインストール先 `/opt/daruma.opt/python` を維持し、Apple やその他の Python 環境を置き換えません。

```sh
/opt/daruma.opt/python/bin/python3 -c 'print("こんにちは、Daruma！")'
```

メインパッケージにはインタープリタ、共有ライブラリ、標準ライブラリと通常のコマンドラインツールが含まれます。`python-devel` はヘッダーとビルド用メタデータ、`python-static-devel` は静的アーカイブ、`python-doc` は上流のマニュアルページ、`python-debug` と `python-debugsrc` は対応する Mach-O デバッグシンボルと C ソースコードを提供します。`python-tkinter` と `python-idle` は任意の GUI コンポーネントで、共通ベースの実行時依存関係ではありません。静的インタープリタアーカイブはネイティブの共有ライブラリとリンクできますが、macOS 用の完全な静的実行ファイルを保証するものではありません。

## Package status

**English:** Daruma release 3.15.3-2 replaces bootstrap release 1, adopts the upstream package name and splits real optional payload. Its corrected local build, original tests and extracted package audits passed. Six non-GUI RPMs were locally signed, installed and verified on 2027-01-01. Tkinter and IDLE were not installed; public release and clean-guest acceptance remain pending. The existing `../drm-python/drm-python.spec` preserves the predecessor until migration acceptance. Both describe one package identity.

**Deutsch:** Daruma-Release 3.15.3-2 ersetzt Bootstrap-Release 1, übernimmt den Upstream-Paketnamen und trennt optionale Inhalte. Korrigierter lokaler Bau, Originaltests und Prüfung der extrahierten Pakete waren erfolgreich. Sechs RPMs ohne GUI wurden am 2027-01-01 lokal signiert, installiert und geprüft. Tkinter und IDLE wurden nicht installiert; öffentliche Veröffentlichung und Abnahme in einer sauberen VM stehen noch aus. `../drm-python/drm-python.spec` erhält den Vorgänger bis zur Abnahme der Migration. Beide gehören zur selben Paketidentität.

**日本語:** Daruma リリース 3.15.3-2 はブートストラップ・リリース 1 を置き換え、上流のパッケージ名を採用し、任意のコンポーネントを分離します。修正後のローカルビルド、上流のテスト、展開した RPM の検証はすべて成功しました。2027-01-01 に GUI を除く 6 個の RPM をローカルで署名、インストール、検証しました。Tkinter と IDLE はインストールしていません。一般公開とクリーンなゲスト環境での受け入れ試験は未完了です。`../drm-python/drm-python.spec` は移行が確認されるまで従来の SPEC として残します。どちらも同じパッケージです。

## Known errors

- **2027-01-01 · [3.15.3-2](knownerrors-3.15.3-2.md)** — Historical Darwin test-environment adaptations retained; native JIT and optional GUI components have distinct acceptance scopes. Corrected pip staging and signed local upgrade verified; clean-guest migration pending.
