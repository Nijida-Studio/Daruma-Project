<p align="right"><a href="../README.md">Package database ↑</a></p>

# cmocka

**[Package identity](../../docs/package-documentation.md#package-identity):** `cmocka` · [upstream](https://cmocka.org/) · Apache-2.0 · **Environment:** Other. [Package Epic #567](https://github.com/Nijida-Studio/Daruma-Project/issues/567) · [Work task #570](https://github.com/Nijida-Studio/Daruma-Project/issues/570).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="cmocka.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

CMocka is a native C unit-testing framework with mock objects, fixtures and assertions. Daruma supplies the shared library, development files, static archive, documentation and matching Darwin debug information separately. It is an optional test provider for libcbor, not part of the common build base.

## Deutsch

CMocka ist ein natives C-Unit-Test-Framework mit Mock-Objekten, Fixtures und Assertions. Daruma liefert die dynamische Bibliothek, Entwicklungsdateien, das statische Archiv, Dokumentation und passende Darwin-Debug-Informationen separat. CMocka ist ein optionaler Testprovider für libcbor und kein Teil der gemeinsamen Buildbasis.

## 日本語

CMocka はモック、フィクスチャ、アサーションを備えたネイティブ C 単体テストフレームワークです。Daruma では共有ライブラリ、開発ファイル、静的アーカイブ、文書、対応する Darwin デバッグ情報を個別に提供します。libcbor 用の任意のテスト依存関係であり、共通ビルド基盤には含まれません。

## Package status

**English:** 2.0.5-1 completed the regular native build with 184 original CTest groups and two staged consumer checks passed. All six signed binary RPMs are installed and verified; clean-guest acceptance pending.

**Deutsch:** Nativer Build 2.0.5-1 abgeschlossen: 184 originale CTest-Gruppen und zwei Staging-Verbrauchertests bestanden. Sechs signierte Binär-RPMs sind installiert und verifiziert; VM-Abnahme steht aus.

**日本語:** 2.0.5-1 の通常のネイティブビルドが完了し、元の CTest 184 グループとステージング済みの 2 テストに成功しました。署名済みの6つのバイナリ RPM はインストールされ、検証済みです。クリーンなゲストでの受け入れ試験は未完了です。

## Known errors

- **2027-01-02 · [2.0.5-1](knownerrors-2.0.5-1.md)** — 184 original CTest groups and both native staged consumers passed.
