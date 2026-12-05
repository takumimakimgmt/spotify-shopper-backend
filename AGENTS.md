# Playlist Shopper backend

開発の進め方だけを書く。製品ルールの詳細は [docs/PROJECT_RULES.md](docs/PROJECT_RULES.md)、サービスの振る舞いの正本は [README.md](README.md) である。同じ説明をここへ複製しない。

## Product invariants

- 通常導線は `GET /api/playlist` で、Spotify のプレイリストメタデータを返す。XML とライブラリ情報は受け取らない。
- 「XMLになし」は、その書き出しの中に一致がなかったことだけを意味する。未所有とは断定しない。レガシーなサーバ照合を使う場合も同じである。
- 所有判定と Mix・バージョン判定は、その経路の照合ルール版に従う。ブラウザは rules version 5、レガシー API は version 3 のままである。画面をレガシー API へ向けない。版の移植やルートの削除は、別の互換性判断と承認が必要である。
- 欠損値を推測で補完しない。`duration_ms` は Spotify が正の整数ミリ秒を返したときだけ保持する。
- 既存の保存データが依存するレスポンス形を、黙って壊さない。
- 画面の日本語と英語はフロントエンドが持つ。このサービスは、既存クライアントが依存するエラー契約を言語の分岐で壊さない。
- Beatport を主、Bandcamp を補助とする。このサービスが店舗リンクを作る場合も、その優先順位を逆にしない。
- 無料で運用する。本番は Render の既存構成を維持する。

数値の制限とトークン契約は `docs/PROJECT_RULES.md` の「実際の制限」を見る。

## Engineering principles

- 実績のある既存技術を優先する。
- 独自実装は、必要性を説明できる場合に限る。
- 変更は最小にする。
- 品質保証の中心は、既存のテストと CI である。
- 性能改善は計測に基づく。未計測の変更を性能改善の完了としない。
- 不要な依存関係や抽象化を追加しない。
- 無関係なリファクタリングをしない。

## Autonomous development

個別タスクで承認された範囲では、次を行う。

- 調査、設計、実装
- テストと自己監査
- 最大3回の自己修正
- 作業ブランチへの commit と push
- Draft PR の作成と更新
- CI の失敗への対応

具体的な問題が解消した時点で終了する。問題がなければ追加監査を繰り返さない。

## Approval boundaries

次は明示的な承認が必要である。

- `main` への merge
- 本番 deploy
- 重大な仕様変更
- 保存データの破壊的変更
- セキュリティ・プライバシー契約の変更
- 有料サービスの導入

## Review policy

依頼の形は [docs/REVIEW_REQUEST.md](docs/REVIEW_REQUEST.md)。

- LIGHT: 表示、文言、ドキュメント。Cursor の自己監査。
- STANDARD: 通常機能、局所的なバグ修正。関連テスト、CI、自己監査。残存リスクに応じて独立レビュー。
- CRITICAL: 照合アルゴリズム、XML 解析契約、データ永続化、重大なセキュリティ・API 契約の変更。独立レビュー必須。

Codex が利用できない場合も、CRITICAL のリリース条件は緩めない。

## Validation

ローカルのテストは README と `docs/PROJECT_RULES.md` にある。

```bash
python -m pytest
```

CI（`.github/workflows/ci.yml`）は次を実行する。

```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
pre-commit run --all-files
pip-audit -r requirements.txt
pytest -q
```

pre-commit は ruff、detect-secrets、環境ファイルの禁止を含む。README のローカル導入は `requirements-dev.txt` だけを書いている。CI は `requirements.txt` も入れる。

このリポジトリの変更だけではブラウザを起動しない。画面に影響する変更の確認はフロントエンドで、既にあるブラウザと合成データだけを使う。個人の XML やライブラリは使わない。

## Completion

完了報告には次を含める。

- タスクの完了条件
- テストと CI の結果
- 未検証事項
- 残存リスク
- 承認が必要な操作

問題がなければ、追加監査は繰り返さない。
