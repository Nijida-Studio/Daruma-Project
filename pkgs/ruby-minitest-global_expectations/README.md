<p align="right"><a href="../README.md">Package database ↑</a></p>

# ruby-minitest-global_expectations

**[Package identity](../../docs/package-documentation.md#package-identity):** `ruby-minitest-global_expectations` · [upstream](https://github.com/jeremyevans/minitest-global_expectations) · MIT · **Environment:** Other. [Package Epic #483](https://github.com/Nijida-Studio/Daruma-Project/issues/483) · [Work task #485](https://github.com/Nijida-Studio/Daruma-Project/issues/485).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="ruby-minitest-global_expectations.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

Minitest global expectations supplies expectation methods directly on Ruby objects. It is a package-specific test dependency for Erubi, not part of the Build Base System. The noarch main package provides two Ruby library files, the real gem specification and license; the optional doc package contains the English upstream README and changelog. No German or Japanese upstream resources are available.

## Deutsch

Minitest global expectations stellt Erwartungsmethoden direkt an Ruby-Objekten bereit. Es ist eine paketspezifische Testabhängigkeit von Erubi, kein Bestandteil des Build Base Systems. Das noarch-Hauptpaket enthält zwei Ruby-Bibliotheksdateien, die Gem-Spezifikation und Lizenz; das optionale doc-Paket enthält das englische Upstream-README und Änderungsprotokoll. Deutsche oder japanische Upstream-Ressourcen stehen nicht zur Verfügung.

## 日本語

Minitest global expectations は Ruby オブジェクトに期待値メソッドを直接追加します。Erubi の個別テスト依存関係であり、Build Base System の一部ではありません。noarch メインパッケージは Ruby ライブラリ 2 ファイル、gem 仕様、ライセンスを提供します。任意の doc パッケージには英語の upstream README と変更履歴が含まれます。ドイツ語・日本語の upstream リソースはありません。

## Package status

**English:** 1.0.2-1 completed the regular native DBS build. The unchanged original suite and exact staged gem passed with Minitest 5.26.2 (34 assertions) and 6.1.0 (36 assertions), Rake 13.4.2, zero failures, errors or skips. Unsigned local candidates await installation and clean-guest acceptance.

**Deutsch:** 1.0.2-1 wurde regulär mit dem nativen DBS gebaut. Die unveränderten Originaltests und das vorbereitete Gem bestanden mit Minitest 5.26.2 (34 Assertions) und 6.1.0 (36 Assertions), Rake 13.4.2, ohne Fehler oder ausgelassene Tests. Unsignierte lokale Kandidaten warten auf Installation und Abnahme in einer sauberen VM.

**日本語:** 1.0.2-1 はネイティブ DBS による通常のビルドを完了しました。元のテストとステージング済み gem は Minitest 5.26.2（34 アサーション）および 6.1.0（36 アサーション）、Rake 13.4.2 で成功し、失敗・エラー・スキップはありません。未署名の候補はインストールとクリーンなゲストでの受け入れ試験を待っています。

## Known errors

- **2027-01-01 · [1.0.2-1](knownerrors-1.0.2-1.md)** — Both original and staged functional profiles green; installation and clean-guest acceptance pending.
