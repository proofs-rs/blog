+++
title = "How Google's Anneal Uses lean-miri to Validate Its Rust Semantics"
date = 2026-11-29T00:00:00+09:00
slug = "how-google-s-zerocopy-project-uses-lean-miri-to-verify-unsafe-rust"
type = "posts"
author = "Yuichi Nishiwaki"
original_url = "https://proofs-rs.hashnode.dev/how-google-s-zerocopy-project-uses-lean-miri-to-verify-unsafe-rust"
rss_guid = "https://proofs-rs.hashnode.dev/how-google-s-zerocopy-project-uses-lean-miri-to-verify-unsafe-rust"
+++

[lean-miri](https://proofs-rs.github.io/lean-miri/) was recently adopted by [Anneal](https://crates.io/crates/cargo-anneal), a Rust verification tool developed as part of Google's [zerocopy](https://github.com/google/zerocopy) project. Following this adoption, [a pull request](https://github.com/proofs-rs/lean-miri/pull/91) from the original author of zerocopy and the creator of Anneal, [Josh Liebow-Feeser](https://github.com/joshlf), has already been merged into lean-miri. One fun thing I want to emphasize here is that lean-miri was developed almost entirely by AI, yet found real-world adoption less than three weeks after its public announcement. I think this shows that, with the right harness, AI can produce truly meaningful and usable artifacts at a speed that would otherwise be impossible.

lean-miri is a port of Rust’s Miri interpreter to the Lean proof assistant, providing an executable formalization of Rust’s MIR semantics. It is designed to enable formal proofs that Rust programs, including those containing unsafe code, are free of undefined behavior. Rather than running lean-miri directly as an end-to-end verifier, Anneal uses its MIR execution model as a reference semantics. Proofs in Anneal show that individual operations in Anneal’s own model correspond to the matching operations in lean-miri.

Anneal lets users state and prove specifications about Rust programs by extracting MIR directly from the Rust compiler. Its verification foundation is proven sound relative to its model of MIR semantics, making the semantic model itself one of the few components that must be trusted. Gaining confidence in the accuracy of this model is therefore central to Anneal's approach.

So this is where lean-miri came in. It provides an independently developed, executable formalization of MIR semantics against which Anneal can check its own model. But to this end, Anneal needed specification and frame lemmas for memory operations—such as how written bytes change and that untouched ranges stay intact—without repeatedly unfolding the interpreter’s internal representation [zerocopy issue #4009](https://github.com/google/zerocopy/issues/4009). Those lemmas are now part of our lean-miri repository, thanks to Josh's contribution in [lean-miri PR #91](https://github.com/proofs-rs/lean-miri/pull/91).

I originally developed lean-miri as a standalone verifier for Rust programs and didn't really expect it to be used as a reference semantics by another verification tool. I hope other Rust verification tools will find it useful in this way too.

What makes this particularly exciting to me in this whole event is that Anneal started using lean-miri less than three weeks after its public announcement. lean-miri was developed almost completely by AI. As we all know, AI-generated software is often associated with slop, and for good reason. But when AI-driven development is backed by a rigorous harness like differential testing against Miri in this case, it can produce software that is not only technically credible but also genuinely useful to others. Of course the current codebase contains a lot of junk code and incorrect abstractions, but as a whole it just works and succeeded in providing value to the community very quickly. I can't wait to see more of this kind of acceleration with AI.

If you have not checked lean-miri out yet, please try it out, and let us know what is missing. Thanks to Josh for the contribution.
