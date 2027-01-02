<p align="right"><a href="../README.md">Package database ↑</a></p>

# libcbor

**[Package identity](../../docs/package-documentation.md#package-identity):** `libcbor` · [upstream](https://github.com/PJK/libcbor) · MIT · **Environment:** Other. [Package Epic #541](https://github.com/Nijida-Studio/Daruma-Project/issues/541) · [Work task #557](https://github.com/Nijida-Studio/Daruma-Project/issues/557).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="libcbor.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

libcbor is a native C library for reading, writing and streaming Concise Binary Object Representation (CBOR) data. Daruma supplies the shared library, development files, static archive, documentation and corresponding native debug information independently. It is an optional dependency of libfido2, not part of the common build base.

## Deutsch

libcbor ist eine native C-Bibliothek zum Lesen, Schreiben und Streamen von Daten im CBOR-Format. Daruma liefert die dynamische Bibliothek, Entwicklungsdateien, das statische Archiv, Dokumentation und passende native Debug-Informationen separat. Die Bibliothek ist eine optionale Abhängigkeit von libfido2 und kein Teil der gemeinsamen Buildbasis.

## 日本語

libcbor は CBOR データの読み書きとストリーミングを提供するネイティブ C ライブラリです。Daruma では共有ライブラリ、開発ファイル、静的アーカイブ、文書、対応するネイティブデバッグ情報を個別に提供します。libfido2 の任意の依存関係であり、共通ビルド基盤には含めません。

## Package status

**English:** 0.15.2-1 completed regular native DBS with all 66 original CTest groups and both native staged consumers passing. Six signed binary RPMs are installed and verified; clean-guest acceptance pending.

**Deutsch:** Nativer Build 0.15.2-1 abgeschlossen: 66 originale CTest-Gruppen und beide native Staging-Verbrauchertests bestanden. Sechs signierte Binär-RPMs sind installiert und verifiziert; VM-Abnahme steht aus.

**日本語:** 0.15.2-1 の通常のネイティブビルドが完了し、元の CTest 66 グループとステージング済みの 2 テストに成功しました。署名済みの6つのバイナリ RPM はインストールされ、検証済みです。クリーンなゲストでの受け入れ試験は未完了です。

## Known errors

- **2027-01-02 · [0.15.2-1](knownerrors-0.15.2-1.md)** — 66 original CTest groups and both native staged consumers passed.
