# SPEC file for drm-gcc
# Daruma — a Nijida Studio project
#
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
#
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
#
# -----------------------------------------------------------------------------
# ODTS Project Information:
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #24
#   https://github.com/Nijida-Studio/Daruma-Project/issues/24
# ODTS Task: #25
#   https://github.com/Nijida-Studio/Daruma-Project/issues/25
# ODTS Task: #26
#   https://github.com/Nijida-Studio/Daruma-Project/issues/26
# ODTS Task: #27
#   https://github.com/Nijida-Studio/Daruma-Project/issues/27
# ODTS Task: #28
#   https://github.com/Nijida-Studio/Daruma-Project/issues/28
# ODTS Task: #29
#   https://github.com/Nijida-Studio/Daruma-Project/issues/29
# ODTS Task: #30
#   https://github.com/Nijida-Studio/Daruma-Project/issues/30
# ODTS Task: #31
#   https://github.com/Nijida-Studio/Daruma-Project/issues/31
# ODTS Task: #32
#   https://github.com/Nijida-Studio/Daruma-Project/issues/32
# ODTS Task: #33
#   https://github.com/Nijida-Studio/Daruma-Project/issues/33
# ODTS Task: #34
#   https://github.com/Nijida-Studio/Daruma-Project/issues/34
# ODTS Task: #35
#   https://github.com/Nijida-Studio/Daruma-Project/issues/35
# ODTS Task: #36
#   https://github.com/Nijida-Studio/Daruma-Project/issues/36
# ODTS Task: #37
#   https://github.com/Nijida-Studio/Daruma-Project/issues/37
# ODTS Task: #38
#   https://github.com/Nijida-Studio/Daruma-Project/issues/38
# ODTS Task: #39
#   https://github.com/Nijida-Studio/Daruma-Project/issues/39
# ODTS Task: #40
#   https://github.com/Nijida-Studio/Daruma-Project/issues/40
# ODTS Task: #41
#   https://github.com/Nijida-Studio/Daruma-Project/issues/41
# ODTS Task: #42
#   https://github.com/Nijida-Studio/Daruma-Project/issues/42
# ODTS Task: #43
#   https://github.com/Nijida-Studio/Daruma-Project/issues/43
# ODTS Task: #44
#   https://github.com/Nijida-Studio/Daruma-Project/issues/44
# ODTS Task: #45
#   https://github.com/Nijida-Studio/Daruma-Project/issues/45
# ODTS Task: #46
#   https://github.com/Nijida-Studio/Daruma-Project/issues/46
# ODTS Task: #47
#   https://github.com/Nijida-Studio/Daruma-Project/issues/47
# ODTS Task: #48
#   https://github.com/Nijida-Studio/Daruma-Project/issues/48
# ODTS Task: #49
#   https://github.com/Nijida-Studio/Daruma-Project/issues/49
# ODTS Task: #50
#   https://github.com/Nijida-Studio/Daruma-Project/issues/50
# ODTS Task: #51
#   https://github.com/Nijida-Studio/Daruma-Project/issues/51
# ODTS Task: #52
#   https://github.com/Nijida-Studio/Daruma-Project/issues/52
# ODTS Task: #53
#   https://github.com/Nijida-Studio/Daruma-Project/issues/53
# ODTS Task: #54
#   https://github.com/Nijida-Studio/Daruma-Project/issues/54
# ODTS Task: #55
#   https://github.com/Nijida-Studio/Daruma-Project/issues/55
# ODTS Task: #56
#   https://github.com/Nijida-Studio/Daruma-Project/issues/56
# ODTS Task: #57
#   https://github.com/Nijida-Studio/Daruma-Project/issues/57
# ODTS Task: #58
#   https://github.com/Nijida-Studio/Daruma-Project/issues/58
# ODTS Task: #59
#   https://github.com/Nijida-Studio/Daruma-Project/issues/59
# ODTS Task: #60
#   https://github.com/Nijida-Studio/Daruma-Project/issues/60

# Stage 3: native three-stage compiler bootstrap on Apple Silicon.
%global gcc_major 16
%global gcc_runtime_dir %{_libdir}/gcc/%{gcc_major}
%global gcc_libexec_dir %{_prefix}/libexec
%global gcc_docdir %{_defaultdocdir}/packages/%{name}
# Preserve compiler and runtime symbols; debug packages are Stage 6.
%global __strip /usr/bin/true
%global __brp_strip %{nil}
%global __brp_strip_static_archive %{nil}
%global __brp_strip_comment_note %{nil}
# RPM 4.20's upstream helper invokes GNU rm --force. Perform the same
# cleanup with portable commands in the install section on macOS.
%global __brp_remove_la_files %{nil}

Name:           drm-gcc
Version:        16.2.0
Release:        7
Summary:        GNU Compiler Collection for Apple Silicon macOS
License:        GPL-3.0-or-later AND GPL-3.0-or-later WITH GCC-exception-3.1 AND GFDL-1.3-no-invariants-or-later
URL:            https://gcc.gnu.org/
Source0:        https://ftp.gnu.org/gnu/gcc/gcc-%{version}/gcc-%{version}.tar.xz
# Source0 SHA256: e6738e29597f733270731aa90600f37ffdc045079dfc27ec7e8192cc81085c3e
# Darwin compatibility patch, pinned to the exact reviewed source.
Patch0:         https://raw.githubusercontent.com/Homebrew/homebrew-core/bf73162a6193d2cb19689d57b1bfa04ff71f15cd/Patches/gcc/gcc-16.2.0.diff
# Patch0 SHA256: 578a78ae0bc62a02f260b6a20c7f23e71deee16ed644e9cb5619247be4df5a71
Patch1:         drm-gcc-16.2.0-optimization-node-identity.patch
# Patch1 SHA256: 0fbfeb0ee0b38883dba3a6602f6d8ae1a4843cccbca1062caa0280800f5ef40a
Patch2:         drm-gcc-16.2.0-darwin-quick-exit.patch
# Patch2 SHA256: 844bdca96d5bd3234f737e1e68815972ea98c71d38b90a4e48a1a46ccf2e2bf2
Patch3:         drm-gcc-16.2.0-darwin-nan-sign.patch
# Patch3 SHA256: 12783c99312163df691a76d282b6335da9c278fda745c5eb7a949df1f7c01273
Patch4:         drm-gcc-16.2.0-darwin-nested-exception.patch
# Patch4 SHA256: f3b7083831aa298bb3ae8419b6f163ed46eff2064dcbde6f07073fb649d89636
Patch5:         drm-gcc-16.2.0-neon-long-double.patch
# Patch5 SHA256: 1a8e2a24d62ff7fb0897522113e7318d86a9a5dcc5d57522ba4d99fdf643cea2
Patch6:         drm-gcc-16.2.0-PR126063-backport.patch
# Patch6 SHA256: fd76458538adf185c77b24efbe90a0bc90681e17209366b52ad483a75570176b
Patch7:         drm-gcc-16.2.0-darwin-aapcs64-assembly.patch
# Patch7 SHA256: d4a170e0233d2b8e8264969e64ada1960e4415985d4e8fb32e267ad540212a92
Patch8:         drm-gcc-16.2.0-darwin-aapcs64-arguments.patch
# Patch8 SHA256: e565d3748d4adee884c17f5f6c8481e176f65a79a72e6215ab282c68172cb078
Patch9:         drm-gcc-16.2.0-darwin-aapcs64-dfp.patch
# Patch9 SHA256: 6b8007da5d081ef848331261fb24b92e7e43da8c83968a84066fc6e59673436f
Patch10:         drm-gcc-16.2.0-darwin-aapcs64-alignment.patch
# Patch10 SHA256: 927b7540e86576766a328ae27743470dd745eb196ad0f0735b840137e3940076
Patch11:         drm-gcc-16.2.0-darwin-aapcs64-va-arg.patch
# Patch11 SHA256: a8bbd195a4acbb157050085b0bd3358549c576a8a42aeb9eafb0f06f0e69be30
Patch12:         drm-gcc-16.2.0-darwin-aapcs64-return.patch
# Patch12 SHA256: 6f1a1ac2adf83ea90b00ce062eb807906377c06edc74664e8cf0de529e6f1068
Patch13:         drm-gcc-16.2.0-darwin-scanasm-labels.patch
# Patch13 SHA256: 98a83f09dd522bb5373af0edcb8a3ad616b35f5b6a2f11b78fd53b791caa7e13
Patch14:         drm-gcc-16.2.0-darwin-cmpbr.patch
# Patch14 SHA256: ca5c8f911baafa6c5f95889e44d391a93faf4493cf86b5d3c42161e89b224321
Patch15:        drm-gcc-16.2.0-darwin-sve-signed-reductions.patch
# Patch15 SHA256: 302b9b91319fb3918771c831df22d38deaf9fff9d0f18d65ebef593988a0fe9b
Patch16:        drm-gcc-16.2.0-darwin-sve-clast.patch
# Patch16 SHA256: 527538190b239574dbe2b8b475a54e8fa09c92d9a952fc18f83217d0020067e6
Patch17:        drm-gcc-16.2.0-darwin-sve-last.patch
# Patch17 SHA256: fa3595ca18601f36a06b1dfbeb3c340cb341f57dc5adfa21eaf22dfb50767493
Patch18:        drm-gcc-16.2.0-aarch64-variant-pcs-elf.patch
# Patch18 SHA256: 0d859560a57a0261cb39a387676d8192239ee14823c000b967dca45fd3e7593c
Patch19:        drm-gcc-16.2.0-darwin-scanasm-calls.patch
# Patch19 SHA256: f264d7dea9aa20ec740de92c4bfb4a8d48726f1a4d56193408702cd4024ea1b8
Patch20:        drm-gcc-16.2.0-darwin-sve-pcs-return.patch
# Patch20 SHA256: 2694fcc5e7f3643486c3dd07527aceb4033682c97df2928d2d1f4e28e6e50862
Patch21:        drm-gcc-16.2.0-aarch64-sve-big-endian.patch
# Patch21 SHA256: 48e5707a40dddb3a01358aa1e696d897471e5596bf39a721b874edbd6ec09503
Patch22:        drm-gcc-16.2.0-darwin-sve-pcs-varargs.patch
# Patch22 SHA256: 42e3b8f376672330795ad1f76b8d9e002f228e4ff3d663ce06432a1b64770b28
Patch23:        drm-gcc-16.2.0-darwin-sve-pcs-stack-clash.patch
# Patch23 SHA256: 155a3aa711ce0ee4d1c400d7ef8123bcab8ec40c0bb66033cb67bcc9abeabf12
Patch24:        drm-gcc-16.2.0-darwin-sve-pcs-saves.patch
# Patch24 SHA256: b09da55fa73a42b71d1db54af0ffa27e74247d399a55406d66cf008f5361b700
Patch25:        drm-gcc-16.2.0-aarch64-sve-big-endian-tests.patch
# Patch25 SHA256: bd0b8f1ea082f224d2a200a38bab8055ebb45bd5ed272cf408ea6e7a5b7e36ca
Patch26:        drm-gcc-16.2.0-aarch64-sve-ilp32.patch
# Patch26 SHA256: fabb769d185a1411e2b1cd4c3cf67102604fcda396823d914acaa7aa7c21ad61
Patch27:        drm-gcc-16.2.0-darwin-sve-extract.patch
# Patch27 SHA256: b20b4d4972c439beb96807a1b6a0fce82137cae5828d99237b7ce1930eefe715
Patch28:        drm-gcc-16.2.0-darwin-scanasm-tailcalls.patch
# Patch28 SHA256: 31b9f3b5d6a34d0c7fdaa4b527630f33b922bffbe8ece2b78cf1191fb6ae7205
Patch29:        drm-gcc-16.2.0-darwin-neon-int64.patch
# Patch29 SHA256: bb1c32fd338149d11998353c2695ce6af14a874bb37ce6a1b90511c8826748d4
Patch30:        drm-gcc-16.2.0-aarch64-big-endian-tests.patch
# Patch30 SHA256: 1e80d5e4908b9b1178fbb565d49c4750ded48e0d38bd1fbcb5b6639ac373f373
Patch31:        drm-gcc-16.2.0-darwin-sve-dwarf-bit-stride.patch
# Patch31 SHA256: a8f58d40667ef850639cbdf72ded18156a5ec6d8b0754e4889a4ee2754de4a9f
Patch32:        drm-gcc-16.2.0-darwin-sve-peel-ind.patch
# Patch32 SHA256: 04108be1740879468da40bf606cc8c527ede0e3200a0a483af63c5df8ca364cf
Patch33:        drm-gcc-16.2.0-aarch64-pr122069-unsigned-char.patch
# Patch33 SHA256: bb0b5ad99dcaea0629b7b6dc8d3dc2e68a22bad50320df6aecdd31765c843e63
Patch34:        drm-gcc-16.2.0-darwin-advsimd-complex.patch
# Patch34 SHA256: bc2c8dd430541255d17ef6975fe779ec4ced91540ff2c98727c8ed2d0327f39b
Patch35:        drm-gcc-16.2.0-aarch64-advsimd-lto.patch
# Patch35 SHA256: 4621ba4ab632aeb283fbcf25acdaed58fb368b3885d082b50aaf2460458c44b4
Patch36:        drm-gcc-16.2.0-aarch64-bfcvt-nosimd.patch
# Patch36 SHA256: f7c6f5fc650e4b186475a4a4e6b7f63e66e98e398f698c2cbd029882197968f7

Patch37:        drm-gcc-16.2.0-darwin-mf8-qimode.patch
# Patch37 SHA256: a6e9b2c11237aea7b79fe81dabf4dc65df4d8614acb6142bd77633318b89075a
Patch38:        drm-gcc-16.2.0-darwin-mf8-type-identity.patch
# Patch38 SHA256: 4017134e4b03617675f2fafbf09406976a3858f8f932829d34c6f3674c403f2c
Patch39:        drm-gcc-16.2.0-darwin-mf8-stack.patch
# Patch39 SHA256: 7e627d08191be9a82a36fc28ec35d5c4c0a7790cf4836baf445b4faca5f11f3e
Patch40:        drm-gcc-16.2.0-darwin-varargs-v01-after-mf8.patch
# Patch40 SHA256: 5ce00673d19a3d34e79b54263387744b6b477f9c5d57f9d68470f30deae3dbec
Patch41:        drm-gcc-16.2.0-darwin-sve-mf8-checks.patch
# Patch41 SHA256: 3b2333e46cc3710f5f901b4b1480d9b94d8b2d7d1e55a40614da3f64496a7027
Patch42:        drm-gcc-16.2.0-plugin-nested-placeholder.patch
# Patch42 SHA256: 04e659db3f74c1f68913e12f1635ce5f0f97775a1961a3c37255887deca7a481
Patch43:        drm-gcc-16.2.0-darwin-errata-compile.patch
# Patch43 SHA256: 525000fb6b2eb812fb5f1d5ccd4967bac8eea49b750f8cd4ba1174b8f25026e1
Patch44:        drm-gcc-16.2.0-darwin-errata-tests.patch
# Patch44 SHA256: 72bad7e98ee3dc9ee3c67b736995791a4bf6e9ebc4f23ca1b6c8880bb8420af1
Patch45:        drm-gcc-16.2.0-darwin-asm-mtune.patch
# Patch45 SHA256: e3c530ffac39bd40bd9214913c388a194ca5c89768ed1e5b0e26578a30bf5464
Patch46:        drm-gcc-16.2.0-darwin-relocatable-pie.patch
# Patch46 SHA256: 986d2206b7f67eab2b21d08b477a56cf835971a3a611451c8db95cabcf260b5e
Patch47:        drm-gcc-16.2.0-darwin-patch-entry-v2.patch
# Patch47 SHA256: 37949ced689e1439bc03694463194ee99b31474aa147ec24d43bc6b07ae3caea
Patch48:        drm-gcc-16.2.0-darwin-entry-cfi.patch
# Patch48 SHA256: 477d5a82a4c3763700fafb02d10c9e52ce0a799fae28a3caef4a9ce31d40671f
Patch49:        drm-gcc-16.2.0-darwin-acle-returns.patch
# Patch49 SHA256: 81131820e421a5580b91893cb6d6a8292d88a2cafb9338bebcfb3c9c9cee7b84
Patch50:        drm-gcc-16.2.0-darwin-alias-diagnostic.patch
# Patch50 SHA256: cb813f0bc65d7bbd5f14b908223a73827501eac0bf9436e0072c977a8c80f278
Patch51:        drm-gcc-16.2.0-darwin-align-max.patch
# Patch51 SHA256: ceb40f89f7993ed394a6cc7dc63accf0d3ce81bbdb4ef3474fcc75001180100b
Patch52:        drm-gcc-16.2.0-darwin-builtin-apply.patch
# Patch52 SHA256: a369253f1ffc020b606e6d4117093e6fb7818be9638a4876a398ff1161850bc0
Patch53:        drm-gcc-16.2.0-darwin-arch-reset.patch
# Patch53 SHA256: 6693a5aebf361de7a8a7122003d2dddcb6792fade435ac491516ee7ae9dced6e
Patch54:        drm-gcc-16.2.0-darwin-mov-abi.patch
# Patch54 SHA256: 752c50cb233bf4a51b6ad249adb07afce38cd8d28a49fa694e6c97467b09a3e2
Patch55:        drm-gcc-16.2.0-darwin-bitint-args.patch
# Patch55 SHA256: 70dd455fecd7e38a2f4b83d60873f2d868b4e25ca60c4f46524050596298162f
Patch56:        drm-gcc-16.2.0-darwin-asan-empty-ranges.patch
# Patch56 SHA256: 829e4e2b1f9df4aaa7ea08e84f6cb35550d3e00c2553a9c840c2aac767a94c64
Patch57:        drm-gcc-16.2.0-darwin-symbol-long-double.patch
# Patch57 SHA256: 26d552806ce22fe8120d4f5d28bb41781511c04a78fe5d78890901809557ce2c
Patch58:        drm-gcc-16.2.0-darwin-auto-init.patch
# Patch58 SHA256: fa164edd0749fed9109cddeb3dcbb9faf4a78721880a0bb1fe42f7fd0ea13d3a
Patch59:        drm-gcc-16.2.0-darwin-bitint-abi.patch
# Patch59 SHA256: 406411742c70160c50db459f5159d6880e04fcf2defcdc4acf1d3c5e23f86d30
Patch60:        drm-gcc-16.2.0-darwin-branch-scans.patch
# Patch60 SHA256: 2d8c7d90029f17e059d2743ef0aa3c5f603507568de15118ccaf2482829927e6
Patch61:        drm-gcc-16.2.0-darwin-bti-trampoline.patch
# Patch61 SHA256: 2b22a6662052fd7cb0ff5d8bf11687a497b0fa438629a00b6c9fbec32e61fcb2
Patch62:        drm-gcc-16.2.0-darwin-callgraph-alias.patch
# Patch62 SHA256: 22d3d4f94b06bf6e39eb75b31eb44244ccceb1b27ff58b4378ba1975efc21823
Patch63:        drm-gcc-16.2.0-darwin-minversion-link.patch
# Patch63 SHA256: 250f47ac77f3fd2f9f08acc05d2beff401895d134834309751337202dd179ca2
Patch64:        drm-gcc-16.2.0-darwin-stack-cfa.patch
# Patch64 SHA256: 53ccfabe3232e6708c96d3992b5cf624c3d2ad9c3801ecc1c7f05c5e54c7150f
Patch65:        drm-gcc-16.2.0-darwin-char-vector.patch
# Patch65 SHA256: 9dfb0557fc01e10c4a6956b4ad42928923d0bead1f8dcd4f419a0cc5628bdadf
Patch66:        drm-gcc-16.2.0-darwin-simd-clone-3.patch
# Patch66 SHA256: 0a73a4a5bcf217c9c8318b2c52b0c0d033e9ef35791e489fbb410a15611b8259
Patch67:        drm-gcc-16.2.0-darwin-simd-clone.patch
# Patch67 SHA256: c53998470b49d1488683f7befa3625d76d0489a3f222ad53482b9010bebd449d
Patch68:        drm-gcc-16.2.0-darwin-toplevel-asm.patch
# Patch68 SHA256: 6854a6b859554646a6a8a3d38c5bf9803ef92cee51124c193f953b5213ae73e7
Patch69:        drm-gcc-16.2.0-ubsan-counted-backing.patch
# Patch69 SHA256: a705e26480ac9a0ff7efe402aff3760fee28c3cda8bd9f9ea0e577b9a49f8187
Patch70:        drm-gcc-16.2.0-darwin-static-chain.patch
# Patch70 SHA256: c41deca78b64f7fdacd11eca2626fb3bcd1247c7fb7ece727e862feb1c4151de
Patch71:        drm-gcc-16.2.0-darwin-dfp-conversions.patch
# Patch71 SHA256: da3fd65e7997e58283ec2c7c52187e03e78d98ced43e31f0bd70a2cfcdf711f1
Patch72:        drm-gcc-16.2.0-darwin-dwarf-scans.patch
# Patch72 SHA256: e1460ae2b2e5384fb00549faa7dc6c9229fdb90d4bec0b031762f1baf7ccea30
Patch73:        drm-gcc-16.2.0-darwin-dwarf-macro-inline.patch
# Patch73 SHA256: fcf87eea71684aaff195237d3de3c3ee5374c514c8244b103f87ad08bfe1c3c2
Patch74:        drm-gcc-16.2.0-darwin-extend.patch
# Patch74 SHA256: 95cb0f41f91690b9381a18ddb63d129cd4799f3af2286f669ecf30c4caf57f86
Patch75:        drm-gcc-16.2.0-darwin-gcov-vla.patch
# Patch75 SHA256: 8edf9962ef080d5def7119d38ec407a8b9e7bf54ba132592a09b84bd4f0e3ca2
Patch76:        drm-gcc-16.2.0-darwin-gcs-abi.patch
# Patch76 SHA256: 5f98b92b896e6da05344c1d085b67b9b62f5e983c6bc9b25be06ab2102f4dae4
Patch77:        drm-gcc-16.2.0-darwin-graphite-scop.patch
# Patch77 SHA256: cec760c1e33350f11dd50e29a25030a16f911790ce8bfa786bf3eab5fff19375
Patch78:        drm-gcc-16.2.0-darwin-stack-guard.patch
# Patch78 SHA256: f702f92896adb65de324d33fb0baf5a69dd8cd328d7377f9d69343a953f2bee7
Patch79:        drm-gcc-16.2.0-darwin-fmv-ifunc.patch
# Patch79 SHA256: d7939a00f916b055dafb20ace50c008468b5ff728fd802006a07f1e2724fd818
Patch80:        drm-gcc-16.2.0-aarch64-ilp32-tests.patch
# Patch80 SHA256: af192e7bf88e5bec6457ff72013b904a7287b237e2336c64e46b0345aeb5d16c
Patch81:        drm-gcc-16.2.0-darwin-bti-arch.patch
# Patch81 SHA256: 440124fe871a27627c4a30fd9b05a74d598dd5b365fbdfd74e0eeaec5b2b9df6
Patch82:        drm-gcc-16.2.0-darwin-jump-table.patch
# Patch82 SHA256: 2a0a89569b85f9a79f146e8f5f706c29c57e6fe35a60cadc69957ade32cfcf19
Patch83:        drm-gcc-16.2.0-darwin-ldapur.patch
# Patch83 SHA256: 6f1f14dfb76017066ee5d9d9cbcd64e1a113ca7a9a55d1a22314baac430cc988
Patch84:        drm-gcc-16.2.0-darwin-ldar.patch
# Patch84 SHA256: 46827768c4892f2a3864d28fd146c7caf8a7da2df064286230e967fdafabbda1
Patch85:        drm-gcc-16.2.0-pr126464-ldbl-range.patch
# Patch85 SHA256: 6c2e694fe7d7b28e807410f9b7c4166f5b1c1dc0d9e80002dd51b52073773139
Patch86:        drm-gcc-16.2.0-darwin-linkage-minos.patch
# Patch86 SHA256: 844728190a4e81a9f237d3441b1206fa8c454a75f118d6ac411e0ac3f429cd44
Patch87:        drm-gcc-16.2.0-darwin-lrint.patch
# Patch87 SHA256: 8537172835e57b348e98e61b4e50046a6652ef1635eb9fac894959c2daa2cab5
Patch88:        drm-gcc-16.2.0-darwin-lto-asm.patch
# Patch88 SHA256: c74cd8768ee95e8a9a3711137e5a926fa6a81c157a619957c441659b962ddce7
Patch89:        drm-gcc-16.2.0-lto-asm-prefix.patch
# Patch89 SHA256: 4e8762b4df07a265cb2ad393afbe65c4351ec1cae6a895ba9f771585aae146af
Patch90:        drm-gcc-16.2.0-darwin-lto-extended-asm.patch
# Patch90 SHA256: 85339b7d1d9ce289c522d0ae451bc580f1dbba81826a096303a4ef2134578392
Patch91:        drm-gcc-16.2.0-darwin-lto-shared-weak.patch
# Patch91 SHA256: 2ce1c196bbbd108663d5c3a0f0dee98926c97d96dc880cf4222fd50804dc1333
Patch92:        drm-gcc-16.2.0-darwin-addressing-scans.patch
# Patch92 SHA256: 572aa9a1157425b560d115f197c6ab08c802ac7c8d4b1e721da3ff21676c6061
Patch93:        drm-gcc-16.2.0-darwin-memtag-frame.patch
# Patch93 SHA256: 7e2153504da96da0e274874f34d51c29a23f5c0ea15654d5d899d0c7a0947eca
Patch94:        drm-gcc-16.2.0-darwin-code-model-tests.patch
# Patch94 SHA256: 4e8d744bc342eb902e0ffc0cc368e7d367026f0ccbb074a77ecaf17890ab286b
Patch95:        drm-gcc-16.2.0-darwin-memtag-init.patch
# Patch95 SHA256: 1403c7ad00f6bc0d9ba6e8c732837d4aad70803d29ed2904fe2d0fb8d0e4f071
Patch96:        drm-gcc-16.2.0-darwin-neon-lane.patch
# Patch96 SHA256: cc209ed5c7e63d66782f8d6617df7539a9b1402331d5f44b9397fab1d3bfff9f
Patch97:        drm-gcc-16.2.0-aarch64-nosimd-extend.patch
# Patch97 SHA256: aebed90b10bbe7d6d120015e52abb5934e807d45516ecda0f7185550f7928eed
Patch98:        drm-gcc-16.2.0-darwin-opt-anchors.patch
# Patch98 SHA256: e15038a62917ad1a1cefd115e9e3f1f036d6343c41297a8aab3e1887725ff308
Patch99:        drm-gcc-16.2.0-darwin-arch-crc.patch
# Patch99 SHA256: 36e5bacaa7ec14120995e0aea21625805a003130a8bac9231596c0c4d7f9e5ac
Patch100:        drm-gcc-16.2.0-darwin-model-relocs.patch
# Patch100 SHA256: 30fa42a473f55d50a58024d53fde22b06d3c72d51ecf4012f0f46fd41be9d604
Patch101:        drm-gcc-16.2.0-darwin-pac-unwind.patch
# Patch101 SHA256: 61b8acc1a25a0447cfc612ff87f0c27a30d48793b930a630c4bc599d5d502aca
Patch102:        drm-gcc-16.2.0-darwin-patch-entry-tests.patch
# Patch102 SHA256: 5cbffabe2b28b1d838cc2edb20593a3f48a45fced0ffd4791377aaa49eff6715
Patch103:        drm-gcc-16.2.0-darwin-pop16.patch
# Patch103 SHA256: 6fb232dd9090f367de505cd5090af6c313d510d9c55e31e9b7116e95a7d24c18
Patch104:        drm-gcc-16.2.0-darwin-preserve-eh.patch
# Patch104 SHA256: 2eceea8a3e8faec0c88126f14999009512bde6db5f20d4d1e377e911330529d1
Patch105:        drm-gcc-16.2.0-darwin-probe-boundaries.patch
# Patch105 SHA256: f4e4807ee83fe61f8352bd0db181d339c644dd1fecb45c10516ae93fa55be20e
Patch106:        drm-gcc-16.2.0-darwin27-pubtypes.patch
# Patch106 SHA256: dde956060c8e60ec732f957df7c85a774489f3a3b49176873ef656b8c84d326f
Patch107:        drm-gcc-16.2.0-darwin-register-diagnostics.patch
# Patch107 SHA256: eafb34862c28ed7fb0676847c911e36622abf99a940ef5791ca5d9acd8e1e041
Patch108:        drm-gcc-16.2.0-darwin-reg-frame.patch
# Patch108 SHA256: 7671a7bdba58a324c1ae66a657287e1b71182f9f8527135a9436d22e424ee113
Patch109:        drm-gcc-16.2.0-darwin-bitfield-align8-32.patch
# Patch109 SHA256: b69b2177a78cefe9b554033010125bfc65984fad3850d073f6aee00d6a390834
Patch110:        drm-gcc-16.2.0-dwarf-cie-init.patch
# Patch110 SHA256: 2931e6bc4710b0f4f97d982b828ffc4769fa1d6abc7e70ebb088b082999ba997
Patch111:        drm-gcc-16.2.0-sarif-backtrace-error.patch
# Patch111 SHA256: 4a268567d5c1f0332f1f71cfa5f5b48bee63cc80116a154b83a061b84c69344d
Patch112:        drm-gcc-16.2.0-darwin-sat-add.patch
# Patch112 SHA256: e6915f5d4d843bbc26749ccfbd8c8037c7c13cbf137f896f59cfac0fc0089cda
Patch113:        drm-gcc-16.2.0-darwin-segaddr-slide.patch
# Patch113 SHA256: a3a02bd48b4cb04df9dd3623eff240e3a219c708a770211db1e42fa123314f69
Patch114:        drm-gcc-16.2.0-darwin-ldapr-sext.patch
# Patch114 SHA256: d0ed7f5acb65be12c71a5c981cc2f7aa0765cbec12404cba426e484d79b34046
Patch115:        drm-gcc-16.2.0-darwin-shadow-fixed.patch
# Patch115 SHA256: 701d310411c03c80d48f513d23f3288cf75ff1e24380c286b8fa29fbbd687531
Patch116:        drm-gcc-16.2.0-darwin-copysign-dumps.patch
# Patch116 SHA256: 706d6f1c48574a001e5e2b1733cbc228f0732dfc2b2123c7f8fad3c82d5b75c7
Patch117:        drm-gcc-16.2.0-darwin-all-sme.patch
# Patch117 SHA256: 4f84e9a585aae50360aa0c8ce79916f93f1333498a9d52c58968dfba3cfe54a0
Patch118:        drm-gcc-16.2.0-darwin-sra-label.patch
# Patch118 SHA256: d8b5082dfc35cd78becbb960365c83cd2afa7580f68ac1d093c5740527b998c6
Patch119:        drm-gcc-16.2.0-darwin-stack-protector.patch
# Patch119 SHA256: 55453abdc3128e0b2084eca10d63028a095d26d28d06df7b6f373c109b48b12f
Patch120:        drm-gcc-16.2.0-darwin-stdarg-dump.patch
# Patch120 SHA256: d443c286b5ff6a2975782ad4cc70b898495620254117ab62208a56f6a0f13739
Patch121:        drm-gcc-16.2.0-darwin-stack-frame-target.patch
# Patch121 SHA256: a6c84ec906a60011ca9ecba3bd06413579b2bff99e2a489813514c59c42acd1e
Patch122:        drm-gcc-16.2.0-darwin-tbz.patch
# Patch122 SHA256: 80aa651d471e66f7437a7bfc9dd716cb50beec3d7858502d74d3108199e61775
Patch123:        drm-gcc-16.2.0-darwin-tls-pr78796.patch
# Patch123 SHA256: 8af174bcf3f306f7e91731b9e0189ce0da2ffef30c550089bf1550d697604869
Patch124:        drm-gcc-16.2.0-darwin-tls-common.patch
# Patch124 SHA256: 2cceb7fb9324f1db1632afd00d9f1838d82f5b1255785842f3a80db5644b86f4
Patch125:        drm-gcc-16.2.0-darwin-apply-stack.patch
# Patch125 SHA256: 5cbd99dd235444f4405c71743a64e158680a6ba6ca899f6e41ce9fbf77f99917
Patch126:        drm-gcc-16.2.0-darwin-cfstring-label.patch
# Patch126 SHA256: 7c562e23ecfbc444eae2e58354cd8ab89e07e452b4090a35b70ec4afec1f7a2c
Patch127:        drm-gcc-16.2.0-darwin-tune-comments.patch
# Patch127 SHA256: 226d9a2411858b1c1a5e32ff1e111d49eeb70f3e10685d3166561cf5c7f3bf4a
Patch128:        drm-gcc-16.2.0-darwin-uaddw.patch
# Patch128 SHA256: 2e9b373f236547736fb038ef9e3e1dd962120bb50d30065c10b0a2ff44dc05f2
Patch129:        drm-gcc-16.2.0-darwin-vdup.patch
# Patch129 SHA256: 4c9dcba0005bb1aea2f4d4ab639df6972c069b05808a642764c32be834035a60
Patch130:        drm-gcc-16.2.0-darwin-popcount-gemm.patch
# Patch130 SHA256: 7de5ccd8fc6415a715b571b38ab7ddea9503ba8375de0f8a199952d938bdae3c
Patch131:        drm-gcc-16.2.0-aarch64-vect-sve-runtime.patch
# Patch131 SHA256: 6276465fb16a0697c98b3782f0977098a574c94747d3130e7867a74ded885cfa
Patch132:        drm-gcc-16.2.0-darwin-vect-alignment.patch
# Patch132 SHA256: 60e65c6848148b78f1812af2eaf563e827ce91eadb7abf26bdb35234e48958c1
Patch133:        drm-gcc-16.2.0-darwin-c-extension-diagnostics.patch
# Patch133 SHA256: b39be50d9027fd7916dcf437002174c507ec2a931fec55d8ebe0f28080e88a1a
Patch134:        drm-gcc-16.2.0-vect-early-profile-v2.patch
# Patch134 SHA256: f2719a72306755e63760d57b1a6169171cda7d20f5d4458bb6a0d8c1bdc95077
Patch135:        drm-gcc-16.2.0-darwin-xar-byte.patch
# Patch135 SHA256: 6115a45c27dffdbd299bf5c796ea01a9742cf4db9a65d3f130cbff5a770d8e84
Patch136:        drm-gcc-16.2.0-darwin-xorsign.patch
# Patch136 SHA256: 10936db546d851024ed630801281ddc9788fbd4441290e2d945503bd7e25d29d
Patch137:        drm-gcc-16.2.0-mf8-va-start-v02.patch
# Patch137 SHA256: c6691e1744568b484867a79739de901e2a6c0732250203927ea10e15cb1d139b
Patch138:        drm-gcc-16.2.0-darwin-bfloat16-diagnostic.patch
# Patch138 SHA256: 17a64dbe016e7a1a71fefdd9870bd963794f67c90ab71ad3ec74f59eb2bafc00
Patch139:        drm-gcc-16.2.0-darwin-table-end.patch
# Patch139 SHA256: d079bee49ab1eafd51206867ca8ef8e6d920be4f6248a4f7b41a31e045c6447b
Patch140:        drm-gcc-16.2.0-darwin-bitfield-align16.patch
# Patch140 SHA256: 8e199fd08040a70197ca6e99f267c22a277167dd66551ee7707a462ef0a2d8a1
Patch141:        drm-gcc-16.2.0-plugin-volatile-null.patch
# Patch141 SHA256: c0ac7e0a59d51f88ed8e875afb5fc7fc0e61a45b06ac661bdf3355ae3c41e7e5
Patch142:        drm-gcc-16.2.0-mf8-lto-type.patch
# Patch142 SHA256: 5e6e3575cbe1ac2c4b71ffa082085c2f92ae52836dcf960bedf7b9b7c4e1da96
Patch143:        drm-gcc-16.2.0-darwin-cxx-aarch64-spelling.patch
# Patch143 SHA256: adec532441fc90276936f8b4be0634b2082bf4b455b654e4b0415b3cfa9c8684
Patch144:        drm-gcc-16.2.0-darwin-cxx-bitfield-align16.patch
# Patch144 SHA256: 98aac16da79f67ec18368d3aefb2ed069e74c7bf92c40ae256ccf727c67239d7
Patch145:        drm-gcc-16.2.0-darwin-cxx-bitfield-align832.patch
# Patch145 SHA256: 8781584e7ab8df0065a05b54ec4243d7317f9c3a773651da5fb23cc64a714c4f
Patch146:        drm-gcc-16.2.0-darwin-libstdcxx-quick-exit.patch
# Patch146 SHA256: e0266de24f3a614987dd85d0e016418f81f7e998657bc685e6152434ec182b86
Patch147:        drm-gcc-16.2.0-darwin-cxx-stshh.patch
# Patch147 SHA256: e0ac6fe14319a4c3e304fe13c555a872d74a6cb9b0d3d4e3a1e273d63e730087
Patch148:        drm-gcc-16.2.0-darwin-cxx-consteval-location.patch
# Patch148 SHA256: 5d3171cb9961d9aa5437b9be4696b201553847e36e45f11d8cd1d1c5afd77749
Patch149:        drm-gcc-16.2.0-darwin-cxx-cfstring-label.patch
# Patch149 SHA256: 31dc6e3364409c6521484cfdc84973d0cfdc2fb1c7408e71a70be28078a51585
Patch150:        drm-gcc-16.2.0-darwin-cxx-dwarf-bit-stride.patch
# Patch150 SHA256: 54a10222aced74d0dc29aa862f7d56c8682c2f7309bc6415bde9ad7806ae778a
Patch151:        drm-gcc-16.2.0-darwin-cxx-float-rank.patch
# Patch151 SHA256: 6dcae9f59e5f445770297b8d54dda384eb4ab25f444c1a06049cf7b961a26083
Patch152:        drm-gcc-16.2.0-darwin-cxx-aarch64-guard.patch
# Patch152 SHA256: c06ae082b0f2ab0a99a3ae933986df7afd2b3459f894cab70b21ad4698bb1e44
Patch153:        drm-gcc-16.2.0-darwin-cxx-icf.patch
# Patch153 SHA256: b2139199f7ee3c546118c5459a41fd0ef99af3200406d1ed3e53c807d25ea911
Patch154:        drm-gcc-16.2.0-darwin-cxx-ipa-composite.patch
# Patch154 SHA256: 70547573c4773f3783e2bb80891d3a64fb0a33bedf34d6d480f02da16b68dfe4
Patch155:        drm-gcc-16.2.0-darwin-cxx-extra-keywords.patch
# Patch155 SHA256: 153b1129115986d72ec14733ff367b3ca8e51c3558a69c0364fd2b87c0412bee
Patch156:        drm-gcc-16.2.0-darwin-cxx-lto-shared.patch
# Patch156 SHA256: 7e321eb83aa3761a4320e53aa5abf9cb1aadbb145c9c63c83ec21b9ded3e143d
Patch157:        drm-gcc-16.2.0-darwin-cxx-mangling.patch
# Patch157 SHA256: 408f491c9a1600ce37e424f3b22265f5a86c474c9232869c0d754b3d15f0db91
Patch158:        drm-gcc-16.2.0-darwin-cxx-fmv-ifunc.patch
# Patch158 SHA256: ce16a83a24a71d9abc4400f4f2519b009a21b6fa72cb8a6296052f4e0aafe6bc
Patch159:        drm-gcc-16.2.0-darwin-cxx-pr109661.patch
# Patch159 SHA256: 7ced957fd17964df187cd290c0afd83aaa9dd573de266170bcd664b08ae6dac2
Patch160:        drm-gcc-16.2.0-darwin-cxx-pac-spaceship.patch
# Patch160 SHA256: 16615acb72830b7b2be95d62a1e595791b59b85702ac9882071ffd476901c71c
Patch161:        drm-gcc-16.2.0-darwin-cxx-sme-exceptions.patch
# Patch161 SHA256: 43fec4912f627eb24cd0e28598ef1ca8f2889751f5251c78800b6dea975e401f
Patch162:        drm-gcc-16.2.0-cxx-weak-declone.patch
# Patch162 SHA256: a63eab2c33bdfd819eb08859fe98665dd65c459808e22bb5261b9856d371f8fb
Patch163:        drm-gcc-16.2.0-darwin-cxx-sync-4.patch
# Patch163 SHA256: d3eb844a32337be9a8791d58a12756e2a5368dfd085ee23907fd6e7ae512ff08
Patch164:        drm-gcc-16.2.0-darwin-libstdcxx-tm-aligned-new.patch
# Patch164 SHA256: cc90dfe9153501272bbfccdbe7abfc54849f0309298b033d4889aeced16100ea
Patch165:        drm-gcc-16.2.0-darwin-dwarf-type-units.patch
# Patch165 SHA256: 77bb86caff6f10973b83380904090e4d5c97ea95f6ad1b2d7adf3eb3bc822254
Patch166:        drm-gcc-16.2.0-darwin-cxx-vector-calls.patch
# Patch166 SHA256: ca57f107bd293e388f14202d2f39b23f24a5cc3d749d5b4188767bbb492797c3
Patch167:        drm-gcc-16.2.0-darwin-cxx-vrp-assert.patch
# Patch167 SHA256: 6666a2be857e93816e002ff5fb23d18b8c8c2ad945499d59ed4abb32c2f3c0e1
Patch168:        drm-gcc-16.2.0-darwin-fortran-include-debug.patch
# Patch168 SHA256: 74b328cd430306c4b3371f3a1c1b94d041edea0e34dad36330d91a70709c3246
Patch169:        drm-gcc-16.2.0-darwin-objc-runtime-api.patch
# Patch169 SHA256: 13a2dd1625671d673e431e11c7d66f268b441cc117eefcf03d6ca20e8a4c4205
Patch170:        drm-gcc-16.2.0-objc-finally-lifetime.patch
# Patch170 SHA256: 991a7875d3a2f1f30cda3d0eccf4c6c90f2c2442418303c84b751f168be6c459
Patch171:        drm-gcc-16.2.0-libobjc-forward-abi.patch
# Patch171 SHA256: 91b9a0c4b30fb51842f27f897941257bd83b2ce09996a0d6ea63169e7d521e91
Patch172:        drm-gcc-16.2.0-darwin-objc-foundation-control.patch
# Patch172 SHA256: b0dc1488905722751478c387b4c938e75bfaa995351a241494101bad7521dcda
Patch173:        drm-gcc-16.2.0-darwin-objcpp-runtime-api.patch
# Patch173 SHA256: d91c732b609bade4bdc86714fcc9fcb5ca6e89f704801946034409200578cd88
Patch174:        drm-gcc-16.2.0-darwin-libgomp-static-aggr.patch
# Patch174 SHA256: c6626faaf77c4e556c17b2c8e98ccf95e248ac824feba6a5bf4f4007e784a785
Patch175:        drm-gcc-16.2.0-darwin-gcov-17.patch
# Patch175 SHA256: dd990e6f3e8e8a38abcccf9fdc7e4f50bf734c7604cfb8b6ec33d2737d8a8faa
Patch176:        drm-gcc-16.2.0-darwin-alignment32.patch
# Patch176 SHA256: de1755d017814109e7f626b2b6983b4f52d9a62327c0976a648b70f75b2c1eaa
Patch177:        drm-gcc-16.2.0-darwin-analyzer-accept.patch
# Patch177 SHA256: 76752284476e9e934c6c343255cd6de0ff10316578c6bd9ecf573ba8c2dccdb4
Patch178:        drm-gcc-16.2.0-darwin-dwarf5-addr-base.patch
# Patch178 SHA256: 95dc0a89f688bd994db7549982742f1f624b4e9c6092550f557c0800fb36ce6e
Patch179:        drm-gcc-16.2.0-darwin-fixincludes-baselines.patch
# Patch179 SHA256: 2ddcb64a3a2ee72a4c48a4624fcb0d2555f43a1ee4ea4d71402bc6708ec585ac
Patch180:        drm-gcc-16.2.0-darwin-nested-types.patch
# Patch180 SHA256: a371ef8cd462d2f38a316f799416c566cfa0926835811b276eeb9095af7e516b
Patch181:        drm-gcc-16.2.0-darwin-sarif-release-urls.patch
# Patch181 SHA256: 9042549e97d4c4ccfc5da2824d5b59784c2415992613ae573ee1f354b5f5d4e7

# #95 validation candidate only
Patch182:       drm-gcc-16.2.0-daruma-pthread.patch
# Patch182 SHA256: 0e5d02a833462a9043ced467ad307efb40ed552d9820699922b32ce5d5cb1c39

# Match adjacent two-location diagnostics with Tcl 8.6.
Patch183:       drm-gcc-16.2.0-gfortran-dg-lineanchor.patch
# Patch183 SHA256: 51f2c6a47a2f3bbc749ce8265b3d3700853319adcf71f6787fb096238bf70cc9
# Keep the public mode and operator in Module1's access clause.
Patch184:       drm-gcc-16.2.0-algol68-module-access.patch
# Patch184 SHA256: be33d81d001c1584114d84faebf944f2fc9b574ce3fb63a23c698b3391646a10
# Use the compiler's BF16 type without an x86-only header.
Patch185:       drm-gcc-16.2.0-jit-portable-bfloat16.patch
# Patch185 SHA256: 1c9bd7f692721f4311f2c96699cc7e45ecee226aa38fb21c1e6e17107bc2ef95
# Load object format detection for the existing alias probe.
Patch186:       drm-gcc-16.2.0-jit-file-format.patch
# Patch186 SHA256: b4e1a87537be4edd2b9cae851710df5a8491d11a57f77ec2de19de59950f0edf

# Keep anonymous record constructors in their normal Mach-O section.
Patch187:       drm-gcc-16.2.0-darwin-anonymous-record-section.patch
# Patch187 SHA256: ebae1e15b9481799f1081fcdb8c3ca050d2628d61e3fa885fc62034a6f3ae6cb
# Support emulated TLS through JIT lowering, lookup and repeated compilation.
Patch188:       drm-gcc-16.2.0-jit-darwin-emutls.patch
# Patch188 SHA256: 8a652776421475b3c7175143c0f3c3b5b68aca10ef40b54bab6f59f9267bbd94

Requires:       daruma-pthread >= 0.1.0
Requires:       daruma-pthread-devel >= 0.1.0
BuildRequires:  daruma-pthread-devel >= 0.1.0
Requires:       daruma-skeleton
Requires:       daruma-base-system
Requires:       drm-gmp
Requires:       drm-mpfr
Requires:       drm-mpc
Requires:       drm-isl
Requires:       drm-zlib
Requires:       drm-zstd
Requires:       drm-libiconv
BuildRequires:  daruma-base-system
BuildRequires:  drm-gmp
BuildRequires:  drm-mpfr
BuildRequires:  drm-mpc
BuildRequires:  drm-isl
BuildRequires:  drm-zlib
BuildRequires:  drm-zstd
BuildRequires:  drm-libiconv
# ODTS #169: native Algol 68 garbage collector.
BuildRequires:  drm-bdw-gc >= 7.6.2
BuildRequires:  drm-m4
BuildRequires:  drm-bison
BuildRequires:  drm-texinfo
BuildRequires:  drm-dejagnu
BuildRequires:  drm-expect
BuildRequires:  drm-tcl
BuildRequires:  drm-graphviz
# ODTS #105: generate the fixincludes checks.
BuildRequires:  drm-autogen
# ODTS #106: run the gcov JSON tests.
BuildRequires:  drm-python-pytest
# ODTS #107: validate GCC diagnostic schemas.
BuildRequires:  drm-python-jsonschema
# ODTS #108: exercise the SARIF schema checks.
BuildRequires:  drm-python-check-jsonschema
BuildRequires:  %{__make}
BuildRequires:  %{__xz}
BuildRequires:  %{__tar}
Provides:       gcc = %{version}-%{release}
Provides:       gcc-c++ = %{version}-%{release}
Provides:       gcc-fortran = %{version}-%{release}

BuildRequires:  drm-gcc >= 16.2.0

%description
Native GNU C, C++, Objective-C, Objective-C++ and Fortran compilers
for Apple Silicon. Versioned commands coexist with Apple Clang and
the system linker, assembler, SDK, and libSystem.

The Stage 3 package uses a full three-stage native compiler bootstrap,
starting with Apple Clang and comparing the resulting GCC stages. Daruma
supplies the numerical and compression libraries, GNU Make, M4, Bison,
Texinfo, DejaGnu, Expect and Tcl. Apple Flex is a temporary host tool.
Algol 68 and libgccjit are optional matching-release subpackages.

%package algol68
Summary:        GNU Algol 68 compiler and runtime
Requires:       %{name} = %{version}-%{release}
Requires:       drm-bdw-gc >= 7.6.2
%description algol68
Native GNU Algol 68 compiler, runtime and language documentation.

%package jit
Summary:        GNU compiler JIT shared library
Requires:       %{name} = %{version}-%{release}
%description jit
Native GCC JIT shared library for programs using GCC's compiler API.

%package jit-devel
Summary:        Development files for the GNU compiler JIT library
Requires:       %{name}-jit = %{version}-%{release}
%description jit-devel
Headers, linker name and API documentation for libgccjit.

%prep
# ODTS #104: bsdtar needs UTF-8 for non-ASCII GCC testsuite paths.
export LC_ALL=en_US.UTF-8
%setup -q -n gcc-%{version}
export LC_ALL=C
%patch -P 0 -p1
%patch -P 1 -p1
%patch -P 2 -p1
%patch -P 3 -p1
%patch -P 4 -p1
%patch -P 5 -p1
%patch -P 6 -p1
%patch -P 7 -p1
%patch -P 8 -p1
%patch -P 9 -p1
%patch -P 10 -p1
%patch -P 11 -p1
%patch -P 12 -p1
%patch -P 13 -p1
%patch -P 14 -p1
%patch -P 15 -p1
%patch -P 16 -p1
%patch -P 17 -p1
%patch -P 18 -p1
%patch -P 19 -p1
%patch -P 20 -p1
%patch -P 21 -p1
%patch -P 22 -p1
%patch -P 23 -p1
%patch -P 24 -p1
%patch -P 25 -p1
%patch -P 26 -p1
%patch -P 27 -p1
%patch -P 28 -p1
%patch -P 29 -p1
%patch -P 30 -p1
%patch -P 31 -p1
%patch -P 32 -p1
%patch -P 33 -p1
%patch -P 34 -p1
%patch -P 35 -p1
%patch -P 36 -p1
%patch -P 37 -p1
%patch -P 38 -p1
%patch -P 39 -p1
%patch -P 40 -p1
%patch -P 41 -p1
%patch -P 42 -p1
%patch -P 43 -p1
%patch -P 44 -p1
%patch -P 45 -p1
%patch -P 46 -p1
%patch -P 47 -p1
%patch -P 48 -p1
%patch -P 49 -p1
%patch -P 50 -p1
%patch -P 51 -p1
%patch -P 52 -p1
%patch -P 53 -p1
%patch -P 54 -p1
%patch -P 55 -p1
%patch -P 56 -p1
%patch -P 57 -p1
%patch -P 58 -p1
%patch -P 59 -p1
%patch -P 60 -p1
%patch -P 61 -p1
%patch -P 62 -p1
%patch -P 63 -p1
%patch -P 64 -p1
%patch -P 65 -p1
%patch -P 66 -p1
%patch -P 67 -p1
%patch -P 68 -p1
%patch -P 69 -p1
%patch -P 70 -p1
%patch -P 71 -p1
%patch -P 72 -p1
%patch -P 73 -p1
%patch -P 74 -p1
%patch -P 75 -p1
%patch -P 76 -p1
%patch -P 77 -p1
%patch -P 78 -p1
%patch -P 79 -p1
%patch -P 80 -p1
%patch -P 81 -p1
%patch -P 82 -p1
%patch -P 83 -p1
%patch -P 84 -p1
%patch -P 85 -p1
%patch -P 86 -p1
%patch -P 87 -p1
%patch -P 88 -p1
%patch -P 89 -p1
%patch -P 90 -p1
%patch -P 91 -p1
%patch -P 92 -p1
%patch -P 93 -p1
%patch -P 94 -p1
%patch -P 95 -p1
%patch -P 96 -p1
%patch -P 97 -p1
%patch -P 98 -p1
%patch -P 99 -p1
%patch -P 100 -p1
%patch -P 101 -p1
%patch -P 102 -p1
%patch -P 103 -p1
%patch -P 104 -p1
%patch -P 105 -p1
%patch -P 106 -p1
%patch -P 107 -p1
%patch -P 108 -p1
%patch -P 109 -p1
%patch -P 110 -p1
%patch -P 111 -p1
%patch -P 112 -p1
%patch -P 113 -p1
%patch -P 114 -p1
%patch -P 115 -p1
%patch -P 116 -p1
%patch -P 117 -p1
%patch -P 118 -p1
%patch -P 119 -p1
%patch -P 120 -p1
%patch -P 121 -p1
%patch -P 122 -p1
%patch -P 123 -p1
%patch -P 124 -p1
%patch -P 125 -p1
%patch -P 126 -p1
%patch -P 127 -p1
%patch -P 128 -p1
%patch -P 129 -p1
%patch -P 130 -p1
%patch -P 131 -p1
%patch -P 132 -p1
%patch -P 133 -p1
%patch -P 134 -p1
%patch -P 135 -p1
%patch -P 136 -p1
%patch -P 137 -p1
%patch -P 138 -p1
%patch -P 139 -p1
%patch -P 140 -p1
%patch -P 141 -p1
%patch -P 142 -p1
%patch -P 143 -p1
%patch -P 144 -p1
%patch -P 145 -p1
%patch -P 146 -p1
%patch -P 147 -p1
%patch -P 148 -p1
%patch -P 149 -p1
%patch -P 150 -p1
%patch -P 151 -p1
%patch -P 152 -p1
%patch -P 153 -p1
%patch -P 154 -p1
%patch -P 155 -p1
%patch -P 156 -p1
%patch -P 157 -p1
%patch -P 158 -p1
%patch -P 159 -p1
%patch -P 160 -p1
%patch -P 161 -p1
%patch -P 162 -p1
%patch -P 163 -p1
%patch -P 164 -p1
%patch -P 165 -p1
%patch -P 166 -p1
%patch -P 167 -p1
%patch -P 168 -p1
%patch -P 169 -p1
%patch -P 170 -p1
%patch -P 171 -p1
%patch -P 172 -p1
%patch -P 173 -p1
%patch -P 174 -p1
%patch -P 175 -p1
%patch -P 176 -p1
%patch -P 177 -p1
%patch -P 178 -p1
%patch -P 179 -p1 -E
%patch -P 180 -p1
%patch -P 181 -p1
%patch -P 182 -p1
%patch -P 183 -p1
%patch -P 184 -p1
%patch -P 185 -p1
%patch -P 186 -p1
%patch -P 187 -p1
%patch -P 188 -p1
/usr/bin/sed -i '' 's|@DARUMA_LIBDIR@|%{_libdir}|g' gcc/config/aarch64/darwin.h libstdc++-v3/src/Makefile.am libstdc++-v3/src/Makefile.in

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH
unset PKG_CONFIG_PATH PKG_CONFIG_SYSROOT_DIR
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
unset LD MACOSX_DEPLOYMENT_TARGET
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
export CPATH="%{_includedir}"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-O2 -g0"
export CXXFLAGS="-O2 -g0"
export CPPFLAGS="-I%{_includedir}"
export LDFLAGS="-L%{_libdir} -Wl,-headerpad_max_install_names"
export CFLAGS_FOR_TARGET="-O2 -g0"
export CXXFLAGS_FOR_TARGET="-O2 -g0"
export FFLAGS_FOR_TARGET="-O2 -g0"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export MAKEINFO="%{_bindir}/makeinfo"
export M4="%{_bindir}/m4"
export BISON="%{_bindir}/bison"
export FLEX=/usr/bin/flex

test "$(/usr/bin/uname -m)" = arm64
test -d "$SDKROOT"
test -x "$MAKEINFO"
test -x "$FLEX"
test -r "%{_includedir}/daruma_pthread.h"
test -r "%{_libdir}/libdaruma_pthread.0.dylib"
test -r "%{_libdir}/libdaruma_pthread.dylib"

darwin_major="$(/usr/bin/uname -r | cut -d. -f1)"
target="aarch64-apple-darwin$darwin_major"

# GCC recommends a separate object tree, outside the source tree.
srcdir="$(pwd -P)"
mkdir -p ../gcc-obj
cd ../gcc-obj
%if 0%{?daruma_resume_gcc}
# Local recovery only: requires --noprep and an already verified full bootstrap.
# The build must have reached stage 3 and passed GCC's stage comparison.
test -f Makefile
test -f config.status
test "$(cat stage_last)" = stage3
test -f compare
test ! -e .bad_compare
for program in xgcc cc1 cc1plus f951; do
    test -x "gcc/$program"
done
echo "Resuming the completed GCC bootstrap; install and tests still run."
%else
# Final host tools inherit POSTSTAGE1_LDFLAGS via STAGE1_LDFLAGS.
# Darwin adds -nodefaultrpaths. Keep the shared wrapper reachable here.
"$srcdir/configure" \
    --build="$target" \
    --host="$target" \
    --target="$target" \
    --prefix="%{_prefix}" \
    --bindir="%{_bindir}" \
    --libdir="%{gcc_runtime_dir}" \
    --libexecdir="%{gcc_libexec_dir}" \
    --mandir="%{_mandir}" \
    --infodir="%{_datadir}/info" \
    --with-sysroot="$SDKROOT" \
    --with-gmp="%{_prefix}" \
    --with-mpfr="%{_prefix}" \
    --with-mpc="%{_prefix}" \
    --with-isl="%{_prefix}" \
    --with-zstd="%{_prefix}" \
    --with-system-zlib \
    --with-libiconv-prefix="%{_prefix}" \
    --with-gcc-major-version-only \
    --program-suffix=-%{gcc_major} \
    --with-pkgversion="Daruma GCC %{version}-%{release}" \
    --enable-languages=c,c++,objc,obj-c++,fortran,algol68,jit \
    --enable-host-shared \
    --enable-algol68-gc \
    --with-target-bdw-gc="%{_prefix}" \
    --enable-checking=release \
    --disable-multilib \
    --with-boot-ldflags="-static-libstdc++ -static-libgcc -Wl,-rpath,%{_libdir}" \
    --enable-bootstrap \
    --disable-nls

# A conservative job count protects the local 24 GiB host from memory pressure.
%{__make} -j4 bootstrap \
    BOOT_CFLAGS="-O2 -g0" \
    BOOT_LDFLAGS="-Wl,-headerpad_max_install_names" \
    LDFLAGS_FOR_TARGET="-Wl,-headerpad_max_install_names"
%endif

%install
%{daruma_compilers}
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export CPATH="%{_includedir}"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export MAKEINFO="%{_bindir}/makeinfo"
srcdir="$(pwd -P)"
cd ../gcc-obj
%{__make} install DESTDIR="%{buildroot}" \
    BOOT_CFLAGS="-O2 -g0" \
    BOOT_LDFLAGS="-Wl,-headerpad_max_install_names" \
    LDFLAGS_FOR_TARGET="-Wl,-headerpad_max_install_names"

# ODTS #104: remove only libcc1 search paths into the bootstrap tree.
objdir="$(pwd -P)"
find "%{buildroot}%{_libdir}" -type f \( -name 'libcc1.*.so' -o -name 'libcc1plugin.*.so' -o -name 'libcp1plugin.*.so' \) -print > daruma-plugins
while IFS= read -r plugin; do
    /usr/bin/otool -l "$plugin" > daruma-load-commands
    /usr/bin/awk '$1 == "cmd" { rpath = ($2 == "LC_RPATH") }
        rpath && $1 == "path" { print $2 }' daruma-load-commands > daruma-rpaths
    set --
    while IFS= read -r dir; do
        case "$dir" in
            "$objdir"/*) set -- "$@" -delete_rpath "$dir" ;;
        esac
    done < daruma-rpaths
    if [ "$#" -gt 0 ]; then
        /usr/bin/install_name_tool "$@" "$plugin"
        /usr/bin/codesign --force --sign - "$plugin"
        /usr/bin/codesign --verify --strict "$plugin"
    fi
done < daruma-plugins

rm -f "%{buildroot}%{_datadir}/info/dir"
test -x "%{buildroot}%{_bindir}/gcc-%{gcc_major}"
test -x "%{buildroot}%{_bindir}/g++-%{gcc_major}"
test -x "%{buildroot}%{_bindir}/gfortran-%{gcc_major}"
test -x "%{buildroot}%{_bindir}/ga68-%{gcc_major}"
test -r "%{buildroot}%{gcc_runtime_dir}/libgccjit.0.dylib"
test -L "%{buildroot}%{gcc_runtime_dir}/libgccjit.dylib"
# Do not install unversioned gcc, cc, c++, g++ or cpp.
for cmd in gcc cc c++ g++ cpp; do
    test ! -e "%{buildroot}%{_bindir}/$cmd"
    test ! -L "%{buildroot}%{_bindir}/$cmd"
done

# gfortran is unambiguous: macOS supplies no native Fortran driver.
if [ ! -e "%{buildroot}%{_bindir}/gfortran" ] && [ ! -L "%{buildroot}%{_bindir}/gfortran" ]; then
    ln -s "gfortran-%{gcc_major}" "%{buildroot}%{_bindir}/gfortran"
fi

/usr/bin/install -d "%{buildroot}%{gcc_docdir}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}"
/usr/bin/install -m 0644 "$srcdir"/README* \
    "%{buildroot}%{gcc_docdir}/"
/usr/bin/install -m 0644 "$srcdir"/COPYING* \
    "%{buildroot}%{_defaultlicensedir}/%{name}/"

cd "$srcdir"

# Match RPM's Libtool archive removal policy using BSD-compatible options.
# Remove symlinks before regular files; never touch static .a archives.
for filetype in l f; do
    find "%{buildroot}" -type "$filetype" -name '*.la' \
        -exec /usr/bin/grep -Fq '.la - a libtool library file' {} \; \
        -exec /bin/rm -f {} \;
done

# A resumed build must not reuse a manifest from an earlier install.
rm -f gcc.files gcc-algol68.files gcc-jit.files gcc-jit-devel.files gcc-staged.paths

%check
%{daruma_compilers}
# ODTS #106: use the RPM-managed test modules with the shared interpreter.
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="%{_libdir}/daruma/python"
export PATH="%{?daruma_check_path:%{daruma_check_path}:}%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
export CPATH="%{_includedir}"
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
# Pass both to make as well: GCC's Makefile overrides environment defaults.
export EXPECT="%{_bindir}/expect"
export TCLSH="%{_bindir}/tclsh"

# Generate the manifest after RPM post-processing (e.g. man/info compression).
# Capture GCC's target-dependent payload without owning shared FHS parents.
# Split optional language/JIT files from the existing core payload.
find "%{buildroot}" ! -type d -print | LC_ALL=C sort > gcc-staged.paths
: > gcc.files
: > gcc-algol68.files
: > gcc-jit.files
: > gcc-jit-devel.files
while IFS= read -r staged; do
    path="${staged#%{buildroot}}"
    case "$path" in
        "%{gcc_docdir}/"*|"%{_defaultlicensedir}/%{name}/"*) continue ;;
        "%{_bindir}/"*|"%{_libdir}/gcc/"*|"%{gcc_libexec_dir}/gcc/"*|"%{_includedir}/"*|"%{_datadir}/info/"*|"%{_mandir}/"*|"%{_datadir}/gcc/"*|"%{_datadir}/gcc-%{gcc_major}/"*|"%{_datadir}/gcc-%{version}/"*) ;;
        *) echo "Unexpected GCC payload: $path" >&2; exit 1 ;;
    esac
    manifest=gcc.files
    case "$path" in
        */libgccjit.h|*/libgccjit++.h|*/libgccjit.dylib|*/libgccjit.info*) manifest=gcc-jit-devel.files ;;
        */libgccjit.*.dylib) manifest=gcc-jit.files ;;
        */ga68|*/ga68-*|*/a681|*/aarch64-apple-darwin*-ga68-*|*/libga68*|*/ga68.info*|*/ga68-*.info*|*/ga68*.1*|*.7algol*|*/algol68/*) manifest=gcc-algol68.files ;;
    esac
    printf '%%s\n' "$path" >> "$manifest"
done < gcc-staged.paths
for manifest in gcc.files gcc-algol68.files gcc-jit.files gcc-jit-devel.files; do
    test -s "$manifest"
done
# Register package-private directories, leaving shared FHS parents alone.
for subtree in "%{gcc_runtime_dir}" "%{gcc_libexec_dir}/gcc" \
    "%{_includedir}/c++/%{gcc_major}" "%{_datadir}/gcc-%{gcc_major}" "%{_datadir}/gcc-%{version}"; do
    if [ -d "%{buildroot}$subtree" ]; then
        find "%{buildroot}$subtree" -type d | LC_ALL=C sort | while IFS= read -r dir; do
            printf '%%s %%s\n' '%%dir' "${dir#%{buildroot}}"
        done >> gcc.files
    fi
done

cd ../gcc-obj

# Run the complete supported native suite. Do not silently hide failures.
# Keep libbacktrace test-specific -g and -gdwarf-5 effective during check.
command -v autogen
command -v dot
dot -V
# ODTS #108: require the CLI that DejaGNU probes separately.
check-jsonschema --version
python3 -c 'import pytest, jsonschema'
test_status=0
%{__make} -k -j4 check CFLAGS="-O2" CFLAGS_FOR_TARGET="-O2" RUNTEST="%{_bindir}/runtest" \
    EXPECT="$EXPECT" TCLSH="$TCLSH" \
    BOOT_CFLAGS="-O2 -g0" \
    BOOT_LDFLAGS="-Wl,-headerpad_max_install_names" \
    LDFLAGS_FOR_TARGET="-Wl,-headerpad_max_install_names" || test_status=$?
find . -name '*.sum' -type f | LC_ALL=C sort > daruma-test-files
test -s daruma-test-files
# Both newly enabled languages must have produced ordinary DejaGnu summaries.
grep -Eq '(^|/)(algol68|ga68)[^/]*\.sum$' daruma-test-files
grep -Eq '(^|/)(jit|libgccjit)[^/]*\.sum$' daruma-test-files
summary="%{buildroot}%{gcc_docdir}/testsuite-summary.txt"
: > "$summary"
while IFS= read -r testfile; do
    echo "$testfile" >> "$summary"
    /usr/bin/grep -E '^# of |^(FAIL|UNRESOLVED|ERROR):' "$testfile" >> "$summary" || :
done < daruma-test-files
cat "$summary"
test "$test_status" -eq 0
if /usr/bin/grep -Eq '^# of (unexpected failures|unresolved testcases|unexpected successes)[[:space:]]+[1-9][0-9]*|^(FAIL|UNRESOLVED|ERROR):' "$summary"; then
    echo "GCC test results need review before this RPM is accepted." >&2
    exit 1
fi

# Inspect the staged native tools and dynamic libraries, including rpaths.
for program in gcc g++ gfortran; do
    test "$(/usr/bin/lipo -archs "%{buildroot}%{_bindir}/$program-%{gcc_major}")" = arm64
done
find "%{buildroot}%{_prefix}" -type f \( -name '*.dylib' -o -perm -111 \) -print > daruma-macho-candidates
while IFS= read -r binary; do
    if /usr/bin/otool -L "$binary" > daruma-linkage 2>/dev/null; then
        # otool's heading contains the staged filename, not a dependency.
        /usr/bin/sed '1d' daruma-linkage > daruma-dependencies
        /usr/bin/otool -l "$binary" | /usr/bin/grep -E '^[[:space:]]*path ' >> daruma-dependencies || :
        if /usr/bin/grep -Eq '/opt/homebrew/|/rpm/build/BUILD/' daruma-dependencies; then
            echo "Unexpected dependency or rpath in $binary" >&2
            cat daruma-dependencies >&2
            exit 1
        fi
    fi
done < daruma-macho-candidates

%files -f gcc.files
%defattr(-,root,wheel,-)
%doc %{gcc_docdir}/
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/COPYING*

%files algol68 -f gcc-algol68.files
%defattr(-,root,wheel,-)

%files jit -f gcc-jit.files
%defattr(-,root,wheel,-)

%files jit-devel -f gcc-jit-devel.files
%defattr(-,root,wheel,-)
