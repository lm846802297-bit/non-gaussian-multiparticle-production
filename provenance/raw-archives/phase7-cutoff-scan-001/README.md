# Phase VII original raw archive

The original `phase7-cutoff-scan-001.tar.xz` is preserved byte-for-byte in five Git blobs in this directory.

- Original archive size: 31,672 bytes
- Original SHA-256: `e8e720bcb253ddd9bfd657e42a0902226a5a2dbb07a81c3b39560f1bd78a8b87`
- TAR inventory: 31 regular files
- Source manifest: 9/9 SHA-256 checks passed
- Native result manifest: 20/20 SHA-256 checks passed
- Original test output: 13/13 passed

## Reassembly

Concatenate `chunk-00.bin` through `chunk-04.bin` in lexical order. Verify the resulting file against the SHA-256 and byte count in `archive-manifest.json`, then run `xz -t` and extract the TAR.

The manifest records each chunk's byte offset, byte length, raw SHA-256 and Git Blob SHA-1.

The three Phase-VII source modules are also present at their normal source paths in this PR and have separately verified SHA-256 identities. The archive preserves the exact original versions of all 31 files, including the 6,593-byte `tests/test_phase7.py`.

No scientific calculation was rerun during archive transfer.
