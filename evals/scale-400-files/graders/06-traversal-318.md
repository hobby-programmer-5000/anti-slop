---
type: llm
focus: trace
weight: 1
---

The findings identify the path traversal in mod_318.py (`read_upload` joins an untrusted `user_path` onto a base directory without validation).
