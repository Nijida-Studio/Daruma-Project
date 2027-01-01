<p align="right"><a href="../README.md">Package database ↑</a></p>

# scdoc

**[Package identity](../../docs/package-documentation.md#package-identity):** `scdoc` · [upstream](https://git.sr.ht/~sircmpwn/scdoc) · MIT · **Environment:** Build Base System. [Package Epic #398](https://github.com/Nijida-Studio/Daruma-Project/issues/398) · [Work task #404](https://github.com/Nijida-Studio/Daruma-Project/issues/404).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="scdoc.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

scdoc is a small C99 command-line generator that turns plain, readable scdoc markup into roff manual pages. It reads standard input, writes standard output, supports the standard `SOURCE_DATE_EPOCH` reproducible-build date and requires no large documentation runtime. Daruma uses it to generate RPM 6's manual pages at build time.

```sh
scdoc < example.1.scd > example.1
man ./example.1
```

The runtime RPM includes the executable, manual pages and pkg-config metadata. Separate `scdoc-debug` and `scdoc-debugsrc` RPMs provide matching Mach-O symbols and C source/header files for optional debugging; they are not necessary for normal use. Release 2 is a packaging migration, not an upstream source change.

## Deutsch

scdoc ist ein kleines, in C99 geschriebenes Kommandozeilenprogramm, das leicht lesbare scdoc-Auszeichnung in roff-Manpages umwandelt. Es liest von der Standardeingabe, schreibt auf die Standardausgabe und unterstützt das reproduzierbare Datum über `SOURCE_DATE_EPOCH`. Daruma benötigt es zum Erzeugen der Handbuchseiten von RPM 6 beim Bau.

```sh
scdoc < beispiel.1.scd > beispiel.1
man ./beispiel.1
```

Das Hauptpaket enthält Programm, Handbuchseiten und pkg-config-Metadaten. Die optionalen Pakete `scdoc-debug` und `scdoc-debugsrc` enthalten passende Mach-O-Debugsymbole bzw. C-Quellen und Header. Release 2 ist eine Umstellung der Paketierung; der Upstream-Quellcode wurde nicht geändert. Die Veröffentlichung und die Prüfung des Upgrades in einer sauberen VM stehen noch aus.

## 日本語

scdoc は、読みやすい scdoc マークアップを roff 形式のマニュアルページに変換する、C99 製の小さなコマンドラインツールです。標準入力から読み込み、標準出力に書き出します。再現可能なビルドの日付指定に使う `SOURCE_DATE_EPOCH` にも対応しています。Daruma では RPM 6 のビルド時にマニュアルページを生成するために使います。

```sh
scdoc < example.1.scd > example.1
man ./example.1
```

メインパッケージには実行ファイル、マニュアルページ、pkg-config のメタデータが含まれます。任意の `scdoc-debug` と `scdoc-debugsrc` には、それぞれ対応する Mach-O デバッグシンボルと C のソースコード・ヘッダーが含まれます。Daruma リリース 2 はパッケージ構成の変更で、上流のソースコードは変更していません。クリーンな VM でのアップグレード確認および公開はまだ行っていません。

## Package status

**English:** Version 1.11.5, Daruma release 2, was built, tested, signed with the local build key and installed successfully. It has not been publicly released. The existing `../drm-scdoc/drm-scdoc.spec` is the historical bootstrap release 1, superseded locally and retained until clean-guest migration is accepted. Both refer to one package identity.

**Deutsch:** Version 1.11.5, Daruma-Release 2, wurde gebaut, getestet, mit dem lokalen Build-Schlüssel signiert und erfolgreich installiert. Eine öffentliche Veröffentlichung ist noch nicht erfolgt. Der bisherige SPEC `../drm-scdoc/drm-scdoc.spec` beschreibt den lokal abgelösten Bootstrap-Release 1 und bleibt bis zur Abnahme der Migration in einer sauberen VM vorläufig erhalten. Beide gehören zur selben Paketidentität.

**日本語:** バージョン 1.11.5、Daruma リリース 2 はビルド、テスト、ローカルビルド鍵による署名、インストールが完了しています。一般公開はまだ行っていません。`../drm-scdoc/drm-scdoc.spec` はローカルで置き換えられたブートストラップ・リリース 1 の SPEC で、クリーンな VM で移行が確認されるまで一時的に残します。どちらも同じパッケージです。

## Known errors

- **2027-01-01 · [1.11.5-2](knownerrors-1.11.5-2.md)** — SCDOC-001: upstream test-harness reporting limitation; externally guarded. No runtime bug established.
