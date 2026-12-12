# 重複テーマ記事の整理（2026-12-12）

2026-12 の月次SEO点検で、同じ検索語を狙う記事が複数あり、評価が分散していると指摘された（費用相場・開発会社の選び方・契約・RFP・ノーコード・要件定義・RAG）。

## 統合（記事を削除し、残す記事へ301リダイレクト）
| 削除した記事 | 統合先 |
|---|---|
| development-cost-market | 083-web-system-development-cost-market-price |
| system-development-cost-breakdown | system-development-estimation-details |
| 015-smb-system-development-cost-standard | system-development-estimation-details |
| how-to-choose-system-development-vendor | 084-system-development-company-selection-checklist |
| new-service-development | 084-system-development-company-selection-checklist |
| contract-types-comparison | 017-non-it-contract-types-risk-management |
| rfp-development-request | 018-simple-rfp-writing-for-non-it-buyers |
| 016-nocode-limitations-real-development-cost | nocode-vs-scratch |
| system-development-requirements-definition-support | requirements-definition-tips |
| rag-enterprise-search-development | rag-chatbot-internal-document-cost |

残す記事は、週次GSCで表示のある記事（083・084・requirements-definition-tips・nocode-vs-scratch）を優先し、表示がない組では、やさしい文章で書き直し済みの新しい記事を残した。削除した記事のうち3本は `editorial_calendar.json` からも外した（残すと再生成される）。削除した記事へのリダイレクト（030/045/060/031/046 など）は、統合先へ直接向け直し、二段転送を作っていない。

## 役割の分け直し（題名・説明文の変更）
- system-development-estimation-details →「見積書の見方」に絞る
- how-to-reduce-system-development-cost →「費用を抑える方法」に絞る
- rag-chatbot-internal-document-cost → 文の題名をやめ「社内RAGチャットボットの構築費用と進め方」に

## 内部リンク（`topic-hub-box`）
各テーマの中心記事（083・084・017・requirements-definition-tips・rag-chatbot-internal-document-cost）の目次の上に「目的別の記事」の一覧を置き、関連記事の目次の上には中心記事への1行リンクを置いた。

## 次の点検で見ること
- 統合先の表示回数・順位が、統合前（2026-12-07 週次）より伸びたか
- 083（webシステム 費用: 40位）、084（システム開発会社 選び方: 56位）
