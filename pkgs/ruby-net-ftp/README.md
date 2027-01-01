<p align="right"><a href="../README.md">Package database ↑</a></p>

# ruby-net-ftp

**[Package identity](../../docs/package-documentation.md#package-identity):** `ruby-net-ftp` · [upstream](https://github.com/ruby/net-ftp) · Ruby OR BSD-2-Clause · **Environment:** Other. [Package Epic #454](https://github.com/Nijida-Studio/Daruma-Project/issues/454) · [Work task #456](https://github.com/Nijida-Studio/Daruma-Project/issues/456).

<table align="right">
  <thead>
    <tr><th>Package files</th><th>Contents</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="ruby-net-ftp.spec">SPEC</a></td><td><a href="#english">English</a></td></tr>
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

Net::FTP is a pure Ruby client library for the File Transfer Protocol (FTP), including support for FTP over TLS (FTPS) through native Ruby OpenSSL. It exposes a Ruby API rather than a standalone command. The upstream gem requires `net-protocol` and `time`, both provided by native Daruma Ruby 4.1. Daruma supplies it as a package-specific dependency for Asciidoctor's original test suite, not a component of the general build base. The noarch main RPM includes the single runtime library file, installed gem specification, short upstream README and license texts. English is the upstream source language; no separate German/Japanese translation resources are supplied.

```ruby
require 'net/ftp'
ftp = Net::FTP.new
puts ftp.closed?
```

This prints `true` before any connection is opened.

## Deutsch

Net::FTP ist eine vollständig in Ruby geschriebene Client-Bibliothek für das File Transfer Protocol (FTP), einschließlich FTP über TLS (FTPS) mit dem nativen Ruby-OpenSSL. Sie bietet eine Ruby-API und kein eigenständiges Kommando. Das Upstream-Gem benötigt `net-protocol` und `time`, die beide vom nativen Daruma-Ruby 4.1 bereitgestellt werden. Daruma verwendet die Bibliothek als paketspezifische Abhängigkeit für die Originaltests von Asciidoctor, nicht als Bestandteil der allgemeinen Buildbasis. Das noarch-Hauptpaket enthält die einzelne Laufzeit-Bibliotheksdatei, die installierte Gem-Spezifikation, das kurze Upstream-README und die Lizenztexte. Englisch ist die Upstream-Quellsprache; separate deutsche oder japanische Übersetzungen werden nicht mitgeliefert.

## 日本語

Net::FTP は File Transfer Protocol（FTP）の純粋な Ruby クライアントライブラリです。ネイティブ Ruby OpenSSL を使用した TLS 経由の FTP（FTPS）にも対応します。独立したコマンドではなく Ruby API を提供します。upstream の gem は `net-protocol` と `time` に依存し、どちらもネイティブ Daruma Ruby 4.1 に含まれます。Daruma では共通のビルド基盤に含めず、Asciidoctor の元のテストスイートに必要な個別依存関係として提供します。noarch のメイン RPM には 1 個のランタイムライブラリファイル、インストール済み gem 仕様、短い upstream README、ライセンス文書が含まれます。upstream のソース言語は英語で、ドイツ語と日本語の独立した翻訳リソースは提供されていません。

## Package status

**English:** 0.3.9-1 completed its regular native DBS build and original upstream suite (85 tests, 491 assertions, no failures/errors/omissions), with verified staged and extracted native FTP activation and ordinary loopback operation. One binary RPM and one SRPM are prepared and digest-verified but unsigned and not installed. Clean-guest acceptance and public release are pending.

**Deutsch:** 0.3.9-1 wurde regulär mit dem nativen DBS gebaut und bestand die Originaltests vollständig (85 Tests, 491 Assertions, keine Fehler oder ausgelassenen Tests). Die native FTP-Aktivierung und der reguläre Betrieb mit lokalen Loopback-Testservern wurden sowohl im Staging als auch aus dem entpackten RPM verifiziert. Ein Binär-RPM und ein Source-RPM sind erstellt und auf Prüfsummen geprüft, aber noch nicht signiert oder installiert. Abnahme in einer sauberen VM und öffentliche Veröffentlichung stehen aus.

**日本語:** 0.3.9-1 はネイティブ DBS による通常のビルドと upstream の元のテストスイート（85 件、491 アサーション、失敗・エラー・省略なし）を完了しました。ステージングと展開済み RPM のネイティブ FTP 有効化、およびローカルループバックでの通常動作を検証済みです。バイナリ RPM とソース RPM は作成済みでダイジェストを検証しましたが、署名とインストールは未完了です。クリーンなゲスト環境での受け入れ試験と一般公開も未完了です。

## Known errors

- **2027-01-01 · [0.3.9-1](knownerrors-0.3.9-1.md)** — Original full test suite and local runtime consumers pass; signing, local installation and clean-guest acceptance pending.
