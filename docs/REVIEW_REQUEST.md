# 独立レビュー依頼

差分と、その差分が依存する周辺コードだけを見る。確認済みの項目は、今回の差分がそれを無効にしていないことだけを確認し、無条件には再監査しない。個人の XML、ライブラリ書き出し、秘密情報は添付しない。

不変条件の正本は [AGENTS.md](../AGENTS.md)、[docs/PROJECT_RULES.md](PROJECT_RULES.md)、[README.md](../README.md) である。

## Review level

LIGHT、STANDARD、CRITICAL のいずれか。基準は `AGENTS.md` の Review policy。

CRITICAL は独立レビューなしにリリースしない。Codex が使えないことは、この条件を緩めない。

## Base / HEAD commit

```bash
git merge-base origin/main HEAD
git rev-parse HEAD
```

- Base:
- HEAD:

## 変更目的

この変更が直すこと。

## 変更ファイル

```bash
git diff --name-only origin/main...HEAD
```

ファイルと、レビューに必要な関数や呼び出し元。

## 維持すべき不変条件

この差分が触れるものだけを書く。

## 実施済みテスト

実行したコマンドと結果。実行していないコマンドは書かない。

## 未検証事項

## 残存リスク

## レビュー対象範囲

見ることと、確認済みのため見なくてよいこと。
