# Contributing · 参与贡献

English and Chinese issues and pull requests are welcome. A short, reproducible report using the fictional reading club is more useful than a screenshot of your own workspace.

欢迎使用中文或英文提交问题与改进。用虚构读书会复现问题，比贴出真实工作区截图更有帮助。

1. **Use a disposable copy.** Never develop inside a filled workspace. / **使用空白副本**，不要在自己的真实工作区开发。
2. **Keep one change per pull request.** For behavior changes, include a test that fails without the fix. Update both languages, or flag the translation you need help with. / 每次提交只解决一个问题。行为变更请附回归测试，并同步双语说明或标记需要协助的翻译。
3. **Preserve published archives.** `templates/lite` and `templates/standard` are Chinese sources; English equivalents are under `templates/en`. Do not edit historical downloads or tags. New releases get new filenames, bilingual notes and SHA-256 manifests. / 保留历史原包和标签，新版用新文件名、双语说明和校验清单。
4. **Run the checks** from the repository root. The tests use temporary copies, not a live account. / 在仓库根目录运行下列测试。测试只使用临时副本，不需要真实账号。

```sh
python3 -m unittest discover -s tests -v
git diff --check
```

Never include credentials, private links, actual receipts, chat logs, working snapshots or personal paths. Check both added files and commit metadata. Contributions are made under the [MIT license](LICENSE).

不要提交凭证、私人链接、真实账单、聊天记录、工作快照或个人路径。提交前检查文件和提交者信息。贡献沿用 [MIT 许可](LICENSE)。
