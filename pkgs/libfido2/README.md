<p align="right"><a href="../README.md">Package database ↑</a></p>

# libfido2

**[Package identity](../../docs/package-documentation.md#package-identity):** `libfido2` · [upstream](https://developers.yubico.com/libfido2/) · BSD-2-Clause · **Environment:** Other. [Package Epic #542](https://github.com/Nijida-Studio/Daruma-Project/issues/542) · [Work task #563](https://github.com/Nijida-Studio/Daruma-Project/issues/563).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="libfido2.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

libfido2 is Yubico's native C library for communicating with FIDO security-key devices. The Darwin backend uses IOKit and CoreFoundation. Daruma supplies the shared library, development files, static archive, command-line tools, English manual pages and matching debug information separately. OpenSSH can use this library for FIDO security-key support. Hardware configuration is not part of this package build.

## Deutsch

libfido2 ist Yubicos native C-Bibliothek für die Kommunikation mit FIDO-Sicherheitsschlüsseln. Das Darwin-Backend nutzt IOKit und CoreFoundation. Daruma liefert die dynamische Bibliothek, Entwicklungsdateien, das statische Archiv, Kommandozeilenwerkzeuge, englische Handbuchseiten und passende Debug-Informationen separat. OpenSSH kann diese Bibliothek zur Unterstützung von FIDO-Sicherheitsschlüsseln nutzen. Hardwarekonfiguration ist nicht Teil dieses Paketbaus.

## 日本語

libfido2 は FIDO セキュリティキーと通信するための Yubico のネイティブ C ライブラリです。Darwin バックエンドは IOKit と CoreFoundation を使用します。Daruma は共有ライブラリ、開発ファイル、静的アーカイブ、コマンドラインツール、英語のマニュアル、対応するデバッグ情報を個別に提供します。OpenSSH の FIDO セキュリティキー対応に使用できます。ハードウェア設定はパッケージビルドの対象外です。

## Package status

**English:** 1.17.0-1 completed regular native DBS; all eight original regression groups and both native staged consumers passed. Seven signed binary RPMs are installed and verified; physical security-key and clean-guest acceptance pending.

**Deutsch:** Nativer Build 1.17.0-1 abgeschlossen: acht originale Regressionstestgruppen und beide native Staging-Verbrauchertests bestanden. Sieben signierte Binär-RPMs sind installiert und verifiziert; Hardware- und VM-Abnahme stehen aus.

**日本語:** 1.17.0-1 の通常のネイティブビルドが完了し、元の回帰テスト 8 グループとステージング済みの 2 テストに成功しました。署名済みの7つのバイナリ RPM はインストールされ、検証済みです。物理セキュリティキーとクリーンなゲストでの受け入れ試験は未完了です。

## Known errors

- **2027-01-02 · [1.17.0-1](knownerrors-1.17.0-1.md)** — Eight original regression groups and both native staged consumers passed.
