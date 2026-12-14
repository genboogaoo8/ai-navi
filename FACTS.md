# AIつかい方ナビ — 公式情報ファクトシート

- 確認日: **2026-12-08**
- ルール: 公式ページ（公式ドメイン）で直接確認できたものだけを「確認済み」とした。公式ページで金額が表示されなかった／取得できなかったものは **UNCONFIRMED** とし、二次情報の金額は採用していない。
- 注意: AI各社のプラン名・料金は変更が非常に速い（下記の通り、確認作業中にも旧情報との差異が複数見つかった）。記事公開直前に再確認すること。

---

## 1. ChatGPT（OpenAI）

出典:
- https://chatgpt.com/pricing （公式料金ページ、2026-12-08取得。金額はページ本文にレンダリングされず、プラン構成・機能のみ確認）
- https://openai.com/index/introducing-chatgpt-go/ （公式発表）
- https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers （公式ヘルプ「About ChatGPT Pro tiers」、2日前に更新）
- https://help.openai.com/en/articles/8542115-chatgpt-business-general-faq （公式ヘルプ Business FAQ）
- https://help.openai.com/en/articles/8792828-chatgpt-business-overview （公式ヘルプ Business overview）

| プラン | 価格（USD） | 価格（JPY） | 主な内容（公式料金ページより） |
|---|---|---|---|
| Free | $0 | UNCONFIRMED | GPT-6とのテキストチャット無制限（乱用防止ガードレール付き）。アップロード付きメッセージ、画像作成、音声チャット、Deep Research、メモリ、Codexはいずれも「Limited（制限付き）」 |
| Go | $8/月（米国価格） | UNCONFIRMED | Freeの上位。ツール付きメッセージ・アップロード・画像作成・音声が拡大、メモリ延長。広告が表示される場合あり。公式発表では無料版の10倍のメッセージ/アップロード/画像作成 |
| Plus | $20/月 | UNCONFIRMED | GPT-6.2の高度な推論モデル、Projects・スケジュールタスク・カスタムGPT、Deep Research拡大、Codex拡大、新機能の早期アクセス。月払いのみ・年払いなし（公式ヘルプ Plus記事） |
| Pro | **3階層制: Pro 100 = $100/月、Pro 200 = $200/月、Pro 500 = $500/月** | UNCONFIRMED | GPT-6 AstraによるPro推論、画像作成は無制限かつ高速（ガードレール付き）、Deep Research最大、メモリ/コンテキスト最大。APIクレジット付帯: 各階層と同額（$100/$200/$500）を毎月付与（公式ヘルプ API credits記事）。Pro 500のみUltrafast含む、Pro 200はCodexのGPT-6.2 Sol Ultrafastのみ |
| Business（旧Team） | Standard席: $25/人/月（月払い）または $20/人/月（年払い）。Premium席: $125/人/月（月払い）または $100/人/月（年払い） | UNCONFIRMED | 共有ワークスペース、管理コンソール、業務データはデフォルトで学習に使われない。2026-08-24以降、Standard+Premium合計で最大200席（公式FAQ）。Enterpriseは個別見積もり |

補足:
- 旧来の「Pro = $200/月 単一プラン」という説明は**古い**。OpenAI公式発表（Go開始時点）では Pro $200 とされていたが、現在の公式ヘルプでは $100/$200/$500 の3階層制になっている。記事では3階層制で書くこと。
- Teamという名称は現行公式では **Business** に改称されている。
- JPY価格: 公式ページ取得範囲ではUSDのみ確認。**JPYは UNCONFIRMED**（アプリストア経由価格は未確認）。

---

## 2. Claude（Anthropic）

出典: https://claude.com/pricing （公式料金ページ、2026-12-08取得）

| プラン | 価格（USD、税別表示） | 価格（JPY） | 主な内容 |
|---|---|---|---|
| Free | $0 | —（無料） | 5時間ごと＋週間
...[truncated 7685 chars]


---

## 追記 2026-12-13: Value AI Writer（GMOデジロック株式会社）

- 出典: https://www.value-domain.com/value-aiwriter/ （公式サイト、確認日 **2026-12-13**）
- 概要: GMOデジロック株式会社が提供するSEO特化の記事生成AI
- 料金（すべて税込・月額）:

| プラン | 月額 | 月の記事数 | 初回増量 |
|---|---|---|---|
| フリー | 0円 | 1 | 3 |
| エントリー | 840円 | 3 | 6 |
| エントリープラス | 1,400円 | 5 | 10 |
| ベーシック（公式表記「人気No.1」） | 2,800円 | 10 | 20 |
| ベーシックプラス | 5,480円 | 20 | 40 |
| プロ | 10,780円 | 50 | 100 |
| エキスパート | 43,780円 | 400 | 800 |

- 1記事あたり目安: ベーシックで約280円〜（初回増量時は約140円〜）
- 生成AI（全プラン共通）: タイトル・見出しはGPT-4o。本文は GPT-4o／GPT-4.1／Claude 4.0／Gemini 2.5 Pro から選択
- 使い方3ステップ: ①キーワード入力→タイトル案選択→見出し構成を選んで生成 ②目視チェック・調整 ③WordPress連携で下書き・投稿
- 主な機能: タイトル生成、見出し構成生成（キーワードから／検索結果を参考に。プロ以上は検索結果から選択も可）、本文生成（見出しごと）、HTML変換、WordPress連携、記事インポート、事前学習、リライト、画像生成、一括記事作成、キーワード発掘、スマホ・タブレット対応
- 公式FAQ: 生成文章は必ずしも正確ではない（公開前確認が必要）／商用利用はコンテンツポリシー・利用規約に従えば可／「1記事」のカウントはタイトル・見出し生成時点で発生
- 支払い方法: クレジットカード、Yahoo!ウォレット、WebMoney、コンビニ決済、銀行振込・郵便振替
- アフィリエイト: A8提携済み（有料プラン購入40%）。a8mat=4BILSQ+201K2A+1JUK+1HL85U（A8_LINKS.md）
- 掲載記事: value-ai-writer

## 追記 2026-12-13: ChatGPT Go（OpenAI）

- 出典: https://help.openai.com/en/articles/11989085-what-is-chatgpt-go （公式ヘルプ「What is ChatGPT Go?」、確認日 **2026-12-13**）、https://chatgpt.com/pricing
- 価格: $8/月（米国価格）。月払いのみ・年払いなし。いつでも解約可。**JPYは UNCONFIRMED**（記事では「日本円での価格は公式未公表」と明記）
- 提供: ChatGPTが使える全ての国。購入は原則USD（一部国で現地通貨請求）
- 無料との違い: 日常のテキストチャットは無料・Goとも無制限。Goは画像生成・ファイルアップロード・高度なデータ分析（Python等）の枠拡大、メモリ（コンテキスト）拡大、プロジェクト／タスク／カスタムGPT／Library利用可、音声モード含む
- 推論: Webは「Think」、モバイルは「+」メニューの「Think harder」で推論モード（GPT-5.6 Luna）。GPT-5.6 Solは含まれない。レガシーモデル（4o等）は利用不可。APIは含まれず別料金
- 広告: 一部地域の対象ユーザーで広告テスト中（Plusは広告なし）→記事では「表示される場合がある」
- 申し込み: ログイン→プロフィールアイコン→「Upgrade Plan」→「Try Go」
- Plusとの整理: Go＝無料プランの枠が足りない人向け／Plus（$20/月、上記1.の表）＝高度な推論・最新機能（早期アクセス）を使いたい人向け
- アフィリエイト: OpenAIに提携プログラムなし（通常リンクのみ、PRカードなし）
- 掲載記事: chatgpt-go

## 追記 2026-12-14: GPT-6.3 Astra（OpenAI）

- 出典: https://openai.com/index/introducing-gpt-6-3-astra/ （OpenAI公式発表、確認日 **2026-12-14**）
- 発表: 2026-12-11。新フラッグシップモデル（コーディング・視覚デザイン・専門業務向け）
- 提供: ChatGPTとCodexで Plus／Pro／Business／Edu／Enterprise へ順次展開。APIモデルID `gpt-6.3-astra`。**無料プランでの提供は公式発表に記載なし**（記事では「公式発表では案内されていない」と記載）
- 利用量: ChatGPT Plus／Pro／Business で GPT-6.2 Astra 比3倍
- API料金（GPT-6.2 Astraから据え置き、100万トークンあたり）: 入力 $8／キャッシュ入力 $0.40／出力 $40。**JPYは UNCONFIRMED**
- API速度: standard／fast 両モードで提供速度25%向上
- 新機能: 初めて音声・動画（動きと音）を直接理解（話者のトーン、背景音、映像の動きと音の対応）。Responses API／Agents API でも利用可
- persistent mode: Codex と Responses API に導入。1リクエストで数時間〜24時間超の自律作業。内部評価（最大24時間/問）: 数学研究問題 78.5%（max effort 67.3%から）、KernelGen 1P 76.5%（同60.8%から）。Codex設定で有効化
- ベンチマーク: Terminal-Bench 4.1 67.3%、Vals Code Migration v1.1 89.6%、ウェブサイト855プロンプト比較でレビュアーは約5回中4回 6.3 を選好
- アフィリエイト: OpenAIに提携なし（通常リンクのみ、PRカードなし）
- 掲載記事: gpt-6-3-astra

## 追記 2026-12-14: Copilot Pro終了／Microsoft 365 個人向けプラン（Microsoft）

- 出典1: Microsoft公式サポート「About Microsoft Copilot Pro」（確認日 **2026-12-14**）: "Copilot Pro is no longer available for purchase; existing subscribers can continue using it until they cancel or support ends on August 1, 2026." → 購入不可、既存契約者は解約またはサポート終了（2026-08-01）まで利用可。継続して extensive な Copilot 利用を望む場合は Microsoft 365 Premium が案内されている
- 出典2: https://www.microsoft.com/en-us/microsoft-365/buy/compare-all-microsoft-365-products （確認日 **2026-12-14**、米国価格USD。**JPYは UNCONFIRMED** → 記事では「日本円価格は公式未公表（米国価格で表示）」と明記）
  - Personal: 月$9.99／年$99.99、1人、同時5デバイス、1TB、Word/Excel/PowerPoint/Outlook/OneNote＋Copilot、無料より高い利用枠
  - Family: 月$12.99／年$129.99、1〜6人（AI機能は契約者のみ）、各人5デバイス、共有2TB
  - Premium: 月$19.99／年$199.99、Familyの内容＋extensive Copilot利用、視覚・音声・画像生成もextensive、高度な調査・分析を含む agentic AI 機能
  - 公式FAQ: Personal=1人、Family=複数人、Premium=extensive AI usage＋限定Copilot機能。フリーランス等には Premium 推奨
  - Pro: FAQに4プラン目として言及あり。**料金は UNCONFIRMED**（記事に金額は書かない）
  - 期間限定割引（例 Premium 初月$13.99）は記事に通常料金として書かない
- 無料Copilot: サブスクなしでもチャット等は無料（制限あり）、有料プランで利用枠が上がる（公式FAQ）。**無料枠の具体的数値は UNCONFIRMED**
- アフィリエイト: Microsoftに提携カードなし（通常リンクのみ）
- 掲載記事: copilot-microsoft365-premium