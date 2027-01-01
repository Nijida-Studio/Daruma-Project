<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — ruby-hoe

[Work task #465](https://github.com/Nijida-Studio/Daruma-Project/issues/465)

## Source patches

None. All 39 published gem files are byte-identical to the pinned source tag. No source defect, upstream fix or test modification is claimed.

## Daruma packaging and test harness

### Native Ruby staging, wrapper and templates

The [SPEC](ruby-hoe.spec) uses the already-installed native Rake13 provider and normal RubyGems dependency resolution in a guarded private GEM_HOME. The generated `sow` wrapper points to Daruma Ruby with the upstream `-w` warning flag retained. The source `bin/sow` itself is byte-identical to upstream. Includes exact library and full private template tree (including hidden `.autotest.erb` required by `sow`). The top-level upstream development-only `.autotest`, test code, Rakefile and Manifest are not installed; they remain in authenticated sources in the SRPM. Remove only the exact copied gem archive from the staged cache, leave shared RubyGems directories owned by Ruby. Preserve the MIT license by installing the entire original README; separate PDF/history in optional doc. No synthetic lang/debug or separate tools RPM for the one native CLI. Actual staged and extracted main-only `sow` project generation in private HOME and directory passed; no Ruby-owned CLI overwritten.

### Original test targets

The exact upstream CI functional targets `rake test` and `rake test:isolated` run unchanged using native Ruby, Rake13.4.2, Minitest6.1.0 and RDoc8.2. No external optional Hoe plugins installed beyond those already included in native Ruby. Ordinary CI installs Minitest only for Hoe; the independent SimpleCov coverage task is not part of that CI profile and has not been run. All original unit assertions and all five isolated files complete successfully. Retest both original targets and exact `sow` template/CLI behavior on upgrade.
