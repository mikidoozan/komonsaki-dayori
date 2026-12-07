# 顧問先だより (komonsaki-dayori)

社労士事務所が顧問先に送る月次ニュースレター(労務・社会保険の改正と期限)を、**公的機関の原文にあたって出典URLつきで下書き**するサービスの、サンプル号・LP・集客計画。

- 想定価格: 月額3,980円(予定)/先行登録受付準備中
- 状態: サンプル号(2026年12月号)完成、LP作成済み、フォーム受付先は未設定(要オーナー承認)、決済(Stripe)は未着手

## 構成
| パス | 内容 |
|---|---|
| `sample/` | サンプル号 2026年12月号(PDF / HTML / Markdown)。社労士向け確認メモつき |
| `docs/` | ランディングページ(GitHub Pages 用)、特商法ページ(プレースホルダー)、プライバシーポリシー(ドラフト) |
| `outreach/outreach-plan.md` | 先行登録獲得プラン(チャネル、X投稿5本、コールドメール雛形、2週間の指標)。**未送信・未投稿のドラフト** |
| `research/VERIFICATION.md` | 各項目の一次情報の検証ログ |
| `tools/` | 号の生成ツール(`issue_data.py` がコンテンツ、`build_issue.py` が HTML/MD/PDF を生成) |

## 事務所名を入れてPDFを作る
```bash
python3 tools/build_issue.py --office "山田社会保険労務士事務所" --contact "TEL 03-xxxx-xxxx" --outdir out --no-memo --no-badge
```
(PDF出力には Google Chrome が必要。`--no-memo` で社労士向け確認メモを除外)

## 先行登録の受付
LP の先行登録は、メールソフトを開く mailto リンクです（受信先: morio.ruka.claba@gmail.com、件名「顧問先だより 先行登録」）。本文には事務所名、お名前、顧問先数の目安、ご要望の記入欄が入ります。
公開を検索に載せたいときは、`docs/index.html` の `noindex` 行を削除してください。

## 公開
GitHub Pages(Settings → Pages → Branch: `main` / `/docs`)。無料プランではリポジトリを Public にする必要があります。
