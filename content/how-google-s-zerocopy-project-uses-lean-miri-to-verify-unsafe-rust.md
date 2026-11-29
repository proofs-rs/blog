+++
title = "How Google's Anneal Uses lean-miri to Validate Its Rust Semantics"
date = 2026-11-24T14:12:30Z
slug = "how-google-s-zerocopy-project-uses-lean-miri-to-verify-unsafe-rust"
type = "posts"
author = "Yuichi Nishiwaki"
original_url = "https://proofs-rs.hashnode.dev/how-google-s-zerocopy-project-uses-lean-miri-to-verify-unsafe-rust"
rss_guid = "https://proofs-rs.hashnode.dev/how-google-s-zerocopy-project-uses-lean-miri-to-verify-unsafe-rust"
+++

lean-miri was recently adopted by Anneal, a Rust verification tool developed as part of Google's zerocopy project. Following this adoption, a pull request from Anneal’s creator, Josh Liebow-Feeser, has already been merged into lean-miri.

[lean-miri](https://proofs-rs.github.io/lean-miri/) ports Rust’s Miri interpreter to Lean. Rather than running lean-miri directly as an end-to-end verifier, Anneal uses its MIR execution model as a reference semantics. Proofs in Anneal show that individual operations in Anneal’s own model correspond to the matching operations in lean-miri.

Anneal lets users state and prove specifications about Rust programs by extracting MIR directly from the Rust compiler. Its verification machinery is proven sound relative to its model of MIR semantics, making the semantic model itself one of the few components that must be trusted. Gaining confidence in the accuracy of this model is therefore central to Anneal's approach.

lean-miri provides an independently developed, executable formalization of MIR semantics against which Anneal can check its own model.

Integrating an executable interpreter into real proofs exposed a clear gap: running an operation is different from proving properties about it ([zerocopy issue #4009](https://github.com/google/zerocopy/issues/4009)). Anneal needed specification and frame lemmas for memory operations—such as how written bytes change and that untouched ranges stay intact—without repeatedly unfolding the interpreter’s internal representation. Josh contributed those lemmas upstream in [lean-miri PR #91](https://github.com/proofs-rs/lean-miri/pull/91), and driving improvements through real downstream use cases like this is a great way for the project to evolve.

I originally developed lean-miri as a standalone verification tool for Rust programs. Seeing it serve as a reference semantics for another verification tool was an unexpected and welcome development. I hope lean-miri will continue to be useful not only as a verifier in its own right, but also as a shared semantic foundation for other Rust verification tools.

If you are building verification tooling for Rust and need a formal baseline, try out lean-miri and let us know what is missing. Thanks to Josh for the contribution.
