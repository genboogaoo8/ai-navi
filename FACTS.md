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
## 追記 2026-12-15: Skydive（OpenAI）

- 出典: https://openai.com/index/meet-skydive/ （OpenAI公式発表「Meet Skydive」、発表 2026-12-14、確認日 **2026-12-15**）
- 概要: ChatGPTデスクトップアプリ（macOS）内の新インターフェース。音声または文字で指示すると、AIが画面を見てクリック・入力・アプリ間移動をリアルタイムに実行。作業を見ながらフィードバック・方向転換が可能
- 画面上に文字・描画・注釈を重ねて表示可能（例: 写真編集ツールのレイヤーマスクのクリック場所を丸で示して使い方を教える）
- 速度: 従来のChatGPTコンピュータ操作より10倍超速い。応答時間は Default tier で17倍、Fastest tier で26倍（比較対象: 同じモデル GPT-6.1 Terra を従来方式の Fast tier で使用）
- OSWorld 2.1: 1タスク平均約2分（従来方式は約11分、精度は同程度）。人間の平均は1タスク1.6時間（公式の参考値）
- 仕組み: 従来はスクリーンショットを撮って送るループ。Skydiveはデスクトップ全体のライブ映像をモデルへストリーミングし、音声は音声トークンとして直接モデルに入力。基盤はGPT-6モデルファミリー（コンピュータ操作はGPT-6.1 Terra）
- プライバシー: Skydiveアプリの画面画像・映像・マイク音声は保存・保持されない。ただし安全チェックで問題検出時は、プロンプト／発話の文字起こし、画面内容のテキスト要約、操作記録が保持される場合あり
- 開始: デスクトップアプリ左下のプロフィール右の新アイコンをクリック。以降はアプリ内アイコン、Dockアイコン、キーボードショートカットでも開始可
- 停止: 画面上の停止ボタン、Escapeキー2回、または開始と同じキーボードショートカット。マウスを動かすとユーザー入力が優先され、いつでも操作を取り戻せる
- 送信やファイルの完全削除など一部操作の前に一時停止してレビューを求める
- 対象: Proユーザー（EEA・英国・スイスを除く全地域）と Business Premium ユーザー（全世界）。上記地域のProとWindows版は「近日対応予定」（**日付は公式未発表**）。無料プランは対象外
- 料金: Skydive自体の追加料金なし。既存のChatGPTとCodexの利用枠から消費。全枠をSkydiveに使った場合の週あたり利用可能時間: Pro 100=週5時間、Pro 200=週10時間、Pro 500（Default）=週25時間、Pro 500（Fastest）=週2.7時間、Business Premium=週5時間。起動時は全員Default速度、FastestはPro 500のみ
- Pro月額（既存FACTS確認済み）: Pro 100=月$100、Pro 200=月$200、Pro 500=月$500。**JPYは UNCONFIRMED**（記事では「日本円価格は公式未公表」と明記）
- 制限: アプリ／Webサイトの応答待ちは人間と同じで、読み込みが遅いページでは速さが制限される。一部アプリは操作速度に上限を設ける場合あり
- 未確認のため記事に書かないもの: macOSの最低バージョン、日本での提供可否の断定、Windows版・対象外地域の提供日
- アフィリエイト: OpenAIに提携プログラムなし（通常リンクのみ、PRカードなし）
- 掲載記事: chatgpt-skydive
## 追記 2026-12-16: 新しいGeminiエージェント（Google）

- 出典: https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/ （Google公式ブログ、発表 2026-12-14、確認日 **2026-12-16**）
- 概要: 新しいGeminiエージェント。1つの継続する会話（新しい「Agent」タブ）で、素早い質問・進行中の計画・バックグラウンドの用事をまとめて扱う
- 料金: 無料（no cost）
- 提供: 米国・カナダ・オーストラリア・韓国の eligible users から展開開始、今後数日で拡大。その他の国へは来年初めに拡大予定。対応OS: Android、iOS、Web、macOS、Windows
- **日本は初期対象4か国に含まれない。日本での提供時期は公式未発表**
- 機能: 毎朝 rundown（その日の優先事項・予定の重なり・受信箱とカレンダーの重要更新）を会話内に表示。日中は必要な時だけ通知（未払い請求書の期限前警告、二重予約の検出、返信が必要な緊急メール、未完了To-Doの提示など）。通知の焦点は自然な言葉で調整可
- Personal Intelligence: 利用者が選んだGoogleアプリ（Gmail、カレンダー、Drive、Photos等）の情報をつなぎ、予定・好み・進行中の計画を理解。複雑な初期設定は不要
- できること: Gmailの下書き返信準備、カレンダーへの予定登録、Webで商品・価格リサーチ、値下げ監視とGoogle Payでの安全な購入（対象商品では今後 Universal Commerce Protocol (UCP) で購入高速化予定）、地元の店への電話（見積もり比較・在庫確認・予約。**対象地域の機能として扱い、日本で使えるとは書かない**）、Google Messages連携はAndroidで近日ベータ（テキスト要約、返信の下書き・送信支援）
- 安全性: Activityで進捗を随時確認・画面操作を引き継げる。メッセージ送信・購入など重要操作は音声または1タップの承認が必要。バックグラウンドのWeb作業は Google Cloud の Agent Compute Engine によるハードウェア分離された専用仮想マシン内で実行。履歴と接続アプリはプライバシー設定で個別管理
- Gemini Live の新エージェント機能（全世界展開）: 新モデル Gemini 4 Live、Android/iOSで無料、70を超える言語・方言に対応。カメラ／画面共有で見せたものを整理して行動に（店の商品スキャン→ウィッシュリスト、収納棚撮影→Googleスプレッドシートで在庫化、オンライン商品比較→Googleドキュメントに保存）。話しながら複数の用事を並行依頼・途中で方向転換可。通話終了後もバックグラウンドで作業が続き、ドキュメント・下書きメール・リサーチができたら通知
- 使い方: Geminiアプリ左メニューの新しい「Agent」タブ（対象国のみ）。Gemini LiveはGeminiアプリのLiveアイコンをタップ
- 未確認のため記事に書かないもの: 日本での提供時期、「来年初め」の対象国に日本が含まれるか、70超言語の具体的な一覧
- アフィリエイト: Googleに提携カードなし（通常リンクのみ、PRカードなし）
- 掲載記事: gemini-agent（ai-search-hikaku からも参照）
## 追記 2026-12-16: Perplexity（AI検索）

- 出典（料金）: https://www.perplexity.ai/pro （Perplexity公式料金ページ、確認日 **2026-12-16**）
- 料金: Free 0ドル／Pro 年払い時 月$17／Max 年払い時 月$167（料金ページ表示はいずれも年払い換算の月額）。**月払い時の料金は UNCONFIRMED**。**JPYは UNCONFIRMED**（記事では「日本円価格は公式未公表」と明記、USDのみ）
- 出典（プラン内容）: Perplexity公式ヘルプのプラン表（2026-12-15時点の確認情報として扱う）
  - Free: 基本検索は実質無制限で出典（引用）付き。Pro Searchは1日3回まで、Researchは月1回まで
  - Pro: モデル選択、Deep Research、ファイル・アプリ作成、画像生成、限定の動画生成、Computerの週次利用枠、4,000ボーナス・クレジット
  - Max: Proの内容＋月10,000 Computerクレジット、35,000ボーナス・クレジット、最高の利用枠、上位推論モデル、優先サポート、新製品への早期アクセス
- 特徴（公式 /pro ページ）: すべての回答にインラインの引用（出典）が付き主張を確認できる。複数のトップAIモデル（GPT-6.2 Sol、Gemini 4 Neon、Gemini 4 Hydrogen、Claude Sonnet 5.5、Kimi K3、GLM 5.3等）からタスクに合うモデルを自動選択／Pro以上でモデル選択可。Computerにアプリやドキュメント作成を依頼できる
- 比較記事での他ツールの扱い: ChatGPT（Free 0ドル／Go 月$8／Plus 月$20、既存FACTS確認済み、検索専用の制限回数は UNCONFIRMED）、Gemini（無料版あり、Google AI Pro 月$19.99、検索回数等は UNCONFIRMED）
- アフィリエイト: 対象プログラムなし（通常リンクのみ、PRカードなし）
- 掲載記事: ai-search-hikaku

## 追記 2026-12-17: Lyria 4（Google DeepMind）

- 出典1: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/ （Google DeepMind公式、発表 2026-12-15、確認日 2026-12-17）
- 出典2: https://blog.google/innovation-and-ai/models-and-research/google-labs/introducing-lyria-4/ （Google公式 Flow Music発表、同日）
- 出典3: https://ai.google.dev/gemini-api/docs/pricing （Gemini API公式料金ページ、確認日 2026-12-17）
- 概要: Googleの最新音楽生成モデル。「スタジオの共同制作者」のように、生成前に曲構成を計画し、自分の録音をもとに作り、1つのセクションや楽器だけを直せる
- 曲の計画: 生成前にタイムスタンプ付き構成表（イントロ／ビルドアップ／バース／コーラス／ブリッジ／アウトロ、各部のBPM・楽器編成・スタイル・歌詞）を作成。曲の長さは45秒〜5分
- 自分の録音が起点: ドラムパターン、ギターリフ、シンセライン、ボーカルテイク等のステム（単一パート録音）をアップロードし、周りに楽器や歌を重ねられる。鼻歌のメロディや5〜20秒のスタイルクリップもアンカーにでき、鼻歌を楽器音に変換も可
- 編集: 特定の時間範囲だけ歌詞書き換え／楽器パッセージ再構成（他は不変）、ステムの抽出・差し替え・再編曲、ボーカルを残したカバー作成、曲全体のジャンル変更（例: アイランドポップ→R&B、アコースティックバラード→エレクトロニック・クラブミックス）
- 歌詞: 表現豊かな歌詞生成（リズム・拍子に同期）。歌詞翻訳は英語・スペイン語・フランス語・イタリア語・ポルトガル語・日本語に対応し、歌手の声質・メロディ・リズムを保持
- 音質: 48kHz、最長5分
- 提供先（2026-12-15から順次）: Google Flow Music（本日から利用可。自分の録音を持ち込み、会話で構成を誘導、ステム／セクション編集、DAWワークフローへ書き出し）／Gemini API・Google AI Studio（Music Playground。APIでは楽器のみのアップロード対応、ボーカルアップロードは近日）／Gemini for business（API経由でプライベートプレビュー、今後数か月で拡大）／Geminiアプリ（対象のGoogle AI Ultra契約者向け早期プレビュー。編集機能と対象拡大は今後数か月）／YouTube Dream Track（Shortsで展開中、Studioは近日）
- API料金（公式料金ページ確認）: Lyria 4 は **1リクエスト $0.10**（曲1曲あたり表示 $0.10 per song）。**無料枠（Free Tier）は Not available＝なし、有料ティアのみ**。編集ターンごとに1リクエストとして課金。安全フィルタでブロックされたリクエストは課金なし。**JPYは UNCONFIRMED**（記事ではUSDのみ、日本円価格は公式未公表と明記）
- 参考（旧モデル、公式料金ページ）: Lyria 3.5 は $0.08 per song、Lyria 3 Clip Preview（30秒）は $0.04、Lyria 3 Pro Preview は $0.08
- 透明性: 生成・編集された全トラックに聞き取れないSynthID音声透かし。Geminiアプリの音声検証またはSynthID検出ポータルで確認可。アーティスト名をプロンプトに入れた場合は幅広いインスピレーションとして扱い、既存コンテンツとの照合フィルタあり
- 限界（公式明記）: 密なミックス内でのごく短い局所修正、細かいミキシング調整、複雑な拍子変更、一部言語の歌詞の発音は改善中
- 未確認のため記事に書かないもの: Flow Music自体の利用料金・無料枠（公式発表に明記なし）、Geminiアプリ早期プレビューの対象国・日本での可否、Google AI Ultraの料金（本記事では触れない）
- アフィリエイト: Googleに提携カードなし（通常リンクのみ、PRカードなし）
- 掲載記事: lyria-4

## 追記 2026-12-18: Muse Video 2 / Muse Image 2（Meta）

- 出典: Meta公式ニュースルーム「Tell Your Story With New Muse Image and Video Features」（発表 2026-12-16、更新 2026-12-17、確認日 **2026-12-18**）。URL: https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/amp/ （監督が公式確認、記事内リンクもこのURL）
- Muse Video 2: 個別クリップは最大30秒、画面に同期した音声付き。1回の依頼から複数シーンのクリップを作ってつなげ、長めの物語動画にできる
- クリップの延長が可能（動き・照明・音声を引き継いで新しい映像を生成）。新しいシーンでは画像や動画を参照として渡し、キャラクターやスタイルの一貫性を保てる
- スタイルの起点として画像から始められる。Ideasタブでプリセットや着想を閲覧できる
- Muse Image 2: MuseとMeta AIの画像生成・編集を強化。ポートレート、商品、ポスター、場所、イラストをよりリアルに。動画編集中にキーフレームを選んで特定のタイムスタンプの変更を指示できる（例「ここは照明を暖かくして、そのあと部屋のワイドショットに切り替えて」）
- 用途: クリエイター・中小企業の広告・コンテンツ制作。広告主向けにはMeta Advantage+クリエイティブの画像生成とAds Creative Studioの動画生成をこれらのモデルが担う
- 開発者: Meta Model API と Muse Code 経由で利用可能
- 展開先（順次強化中）: Instagram（写真を短いスタイル付き動画にする新しい動画エフェクト、ストーリー向け）／Edits（新しいエフェクト）／WhatsApp・Messenger・InstagramのDirect（Meta AIチャット内で画像生成・編集を強化）
- 透明性: MuseまたはMeta AIで生成した画像・動画には、AI生成と示す見えない透かし技術 Content Seal が入る
- **料金: 公式発表に記載なし＝UNCONFIRMED**（記事では「料金は公式発表では明示されていません」と明記し、無料・有料とも断定しない）
- **日本での提供範囲: 公式発表に明示なし＝UNCONFIRMED**（記事でその旨を明記）
- アフィリエイト: Metaに提携カードなし（通常リンクのみ、PRカードなし）
- 掲載記事: muse-video-2（新カテゴリ「AI動画生成」、slug video）

## 追記 2026-12-18: Claude for Outlook（Anthropic）

- 出典1: https://claude.com/changelog/claude-for-outlook-generally-available 「Claude for Outlook is now generally available」（Anthropic公式、確認日 **2026-12-18**）
- 出典2: https://claude.com/docs/office-agents/outlook Anthropic公式ドキュメント「Use Claude for Outlook」（確認日 **2026-12-18**）
- 概要: Outlook向けClaudeアドインがパブリックベータを終了し正式版（GA）に。全ての有料プランで利用可能。これでExcel／PowerPoint／Word／Outlookの4つのMicrosoft 365向けClaudeアドインがすべて正式版
- できること: 未読メールの仕分け（トリアージ）、長いスレッドの要約、返信の下書き作成。自分の文体の学習も可能。下書きは送信されず作成画面に下書きのまま残る（自動送信なし）
- 対応環境: Outlook on the web、新しいOutlookとクラシックOutlook（Windows）、Outlook on Mac。Windows版・Mac版はMicrosoft 365サブスクリプションが必要。全クライアントでメールボックスがExchange Online上にあることが必要。Mac版はmacOS 13.3以降
- 対象プラン: Pro／Max／Team／Enterprise（公式ドキュメント）。無料プランでは利用不可
- 始め方: Microsoft Marketplaceからインストール。ベータ利用者は対応不要。インストール・権限・管理者同意の扱いはベータ時と同じ
- Claude料金（既存FACTS確認済み、2026-12-08 claude.com/pricing）: Free 0ドル、Pro 月$20（年払い換算 月$17）、Max 月$100から
- **アドイン単体の料金: 公式案内なし＝UNCONFIRMED**（記事では有料プランで使える機能として紹介）。Team／Enterpriseの料金は本記事では記載しない
- アフィリエイト: Anthropicに提携カードなし（通常リンクのみ、PRカードなし）
- 掲載記事: claude-outlook

## 追記 2026-12-19: GPT-Live-1.2（OpenAI）

- 出典: OpenAI公式発表「Introducing GPT-Live-1.2」 https://openai.com/index/introducing-gpt-live-1-2/ （発表 2026-12-18、確認日 **2026-12-19**、監督が公式確認）
- 概要: OpenAIの最も賢く自然な音声モデル。全二重（full-duplex）動画にネイティブ対応し、聞く・話す・見るを同時にできる
- ChatGPTのデフォルト音声モデル: Plus／Pro／Business／Enterprise は GPT-Live-1.2、Free／Go は GPT-Live-1.2 Quip
- ライブ動画と画面共有: iOS／Android の ChatGPT で Plus／Pro／Business／Enterprise 向け。Advanced Voice は今月（2026-12）上旬に終了済み
- 使い方: 音声会話を開始し右上の動画アイコンをタップでライブ動画。画面共有は音声会話中の「+」メニューから「Share screen（画面を共有）」
- 声: ChatGPTでは新しい声15種類を追加し合計41の声・11言語。APIでは新しい声10種類を追加し合計40の声
- 開発者: OpenAI APIでも利用可（全二重動画対応）。応答の速さを調整する新パラメータ speech_eagerness
- ベンチマーク: 動画ベンチマーク5本中4本で他モデル以上か同点、音声ベンチマーク5本中4本で最高
- 用途例（公式）: 家具の組み立て手順案内、海外旅行での看板・メニューの翻訳、故障した食洗機などの手順案内、画面を見せながらのアプリ操作案内
- 注意点（公式）: 素早い動きを見逃す、小さい文字を読み間違える、実際は飛ばした手順を「できた」と言う場合がある
- **料金: GPT-Live-1.2自体の新料金は公式発表なし＝UNCONFIRMED**。使うにはChatGPTのプランが必要で、ライブ動画はPlus（月20ドル）以上が対象、Free／GoはQuip。**API料金の金額は未確認のため記事に書かない**。**JPYは公式未公表**
- アフィリエイト: OpenAIに提携プログラムなし（通常リンクのみ、PRカードなし）
- 掲載記事: gpt-live-1-2（カテゴリ ChatGPT入門）

## 追記 2026-12-19: Gemini Helium（Google）

- 出典: Google公式ブログ「Introducing Gemini Helium」 https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/ （発表 2026-12-18、確認日 **2026-12-19**、監督が公式確認）
- 概要: 大量処理・並列サブエージェント・複雑な日常業務向けの高速・効率モデル。新しいGeminiエージェントのデフォルトモデル
- API料金: 入力 100万トークンあたり **$1.5**、出力 100万トークンあたり **$7.5**。コンテキストウィンドウ 100万トークン。**JPYは公式未公表**（記事ではUSDのみ）
- 提供先: Gemini API、Google AI Studio、Google Antigravity、Gemini for business、Geminiアプリ、Google検索のAI Mode（Google AI Pro／Ultra契約者向け）
- 前モデル Gemini Hydrogen との比較（すべてGoogle公式発表の数値）: デフォルトの思考設定でHydrogenの最高知能スコアに匹敵しながら出力トークンは40％超削減。社内ライブコーディングテストで medium思考時に推定コスト20〜30％減、xhighではコーディングターンが最大2倍高速。開発者によるキャンセル・差し戻しが40％減
- ベンチマーク: Artificial Analysis Intelligence Index v5.1 で xhigh時に55（Hydrogenは50）。Zapier AutomationBench v1.5 で52.0％
- API開発者向けに minimal（最小）の思考レベルを再導入
- アフィリエイト: Googleに提携プログラムなし（通常リンクのみ、PRカードなし）
- 掲載記事: gemini-helium（カテゴリ 定番AI比較）

## 追記 2026-12-20: Claude クイックライト／ライブ翻訳（Anthropic）

- 出典1: https://claude.com/resources/articles/talk-instead-of-type （Anthropic公式「Talk instead of type with Claude in more apps and languages」、発表 2026-12-17、確認日 **2026-12-20**、監督が公式確認）
- 出典2: https://support.claude.com/en/articles/18981055 （公式ヘルプ「Use quick write in Claude Desktop」、更新 2026-12-18、確認日 2026-12-20）
- 出典3: https://claude.com/changelog （2026-12-17分に quick write／ライブ翻訳／言語拡大を掲載）
- クイックライト: Claudeデスクトップアプリのベータ機能。Mac／Windows／Linuxで有効化すると、ほぼすべてのアプリ・Webサイトで、カーソルのある場所にショートカットキーを押しながら話すと文字が入力される。言い直しは自動で整えられる（例「3時に会おう、いや4時で」が「4時に会おう」に）。別のショートカットでClaudeに文章作成・編集を依頼でき、選択した文章の書き換えも可能
- プライバシー: 押している間だけ聞き取り、スクリーンショットは撮らない。未選択の画面テキストを読む必要がある場合は先に許可を求める（アプリ／サイトごとに常時許可も選択可）。音声は保存されない。リクエストと整え済み口述はテキストとして保存される。口述・依頼はモデル学習に使われない（安全レビューでフラグされた場合を除く）
- 対象プラン: Free／Pro／Max／Ultra のベータ。Team／Enterprise はまだ対象外。ターミナルとパスワード欄では動作しない。管理対象PCではIT管理者の許可が必要な場合あり
- ヘルプ詳細: 口述は2分で自動停止、Escでキャンセル（整形中は言ったまま入力）。リクエストと整え済み口述はチャット履歴に出ないが利用枠を消費する。設定は Settings > Desktop app の Quick write でキー変更・Clean up dictation のオンオフ等が可能。保存した口述は Settings > Privacy で確認・削除可
- 言語拡大（全プラン）: 口述は60言語（従来23）、音声モードは50言語（従来15）。英語以外はベータ
- ライブ翻訳: ベータ。iPhone／Android の Claude アプリで Pro／Max／Ultra 向け。1台のスマホを共有し、相手の言語へ音声で翻訳し合える。音声モードの全50言語に対応。相手に翻訳中であることを伝えること、重要な内容は再確認すること（誤りがあり得る）と公式が注意
- 音声モードのタスク実行: 音声でプレゼン作成・ドキュメント作成・スプレッドシート更新などを依頼し、話し続けながら作業させられる。対象は Pro／Max／Ultra／Team
- 始め方: デスクトップアプリをダウンロード／更新し、設定でクイックライトをオンにする。ライブ翻訳はモバイルアプリを更新し、チャットで「フランス語を話す人と会話したい」等と頼む
- Claude料金（既存FACTS確認済み、2026-12-08 claude.com/pricing）: Free 0ドル、Pro 月$20（年払い換算 月$17）、Max 月$100から、Ultra 月$200。**クイックライト単体の料金は公式案内なし**（プラン内機能として紹介し、追加料金があるとは書かない）
- **日本語が口述60言語に含まれるかは公式発表本文では未確認**（記事では断定しない）
- アフィリエイト: Anthropicに提携カードなし（通常リンクのみ、PRカードなし）
- 掲載記事: claude-quick-write

## 追記 2026-12-20: ChatGPT for Marketing（OpenAI）

- 出典: https://openai.com/index/market-beyond-your-means/ （OpenAI公式発表「Market beyond your means」、確認日 **2026-12-20**、監督が公式確認。二次報道では2026-12-18発表）
- 概要: マーケティング業務向けの仕組み「ChatGPT for Marketing」を発表。新しいMarketingプラグインが、すでに使っているツールとChatGPTをつなぎ、顧客リサーチ・ブランドガイドライン・過去のキャンペーンを参照して、次のキャンペーンの企画・制作・効果測定を支援する
- プラグインの学習: 開始時に、ガイド・テンプレート・デザインシステム・リサーチ等「文脈がどこにあるか」を示すと、プラグインを使うたびに適切な文脈を取り込み、ブランドに沿った一貫した成果物を支援する
- 連携の6段階（公式発表に名前が挙がった例）:
  1. ブランドガイドラインと素材: Dropbox／Brandfolder で承認済み商品写真を探す、Notion でボイスガイド確認、Slack でチームの決定事項を把握
  2. 顧客・市場リサーチ: Ahrefs／Profound の検索動向と SurveyMonkey の回答を比較、Exa／Tinyfish で競合の答え方を確認
  3. 企画とブリーフ作成: Asana／Airtable／Hightouch／monday.com のローンチ計画から始め、Gamma／Beautiful.ai でレビュー用ピッチに
  4. ビジュアルとLPのデザイン: Adobe Creative Cloud／Canva／Figma で広告案、Replit／Lovable でクリック先ページのモックアップ
  5. 動画・音声・広告の制作: Higgsfield／Magnific で新しいオープニング、CapCut／vidIQ／Adobe Express／Remotion で短縮版、Suno でサウンドトラック
  6. チャネル管理と効果測定: ActiveCampaign／Salesforce Marketing Cloud／HubSpot でメール下書き、Postiz でSNS投稿、Adobe Customer Journey Analytics／Supermetrics で公開後の結果比較
  - 公式ページの連携一覧画像には上記のほか Mailchimp／Shopify／Runway／HeyGen／Descript／Framer／Brandwatch／Meltwater／Semrush／Smartsheet 等も掲載
- 始め方（公式の3ステップ）: ①MarketingプラグインをChatGPTにインストール ②ツールと連携 ③マーケティングSpaceにブランドのアイデンティティを構築（ガイド・テンプレート・過去キャンペーンの場所を伝え、見つけた内容を確認して保存するものを選ぶ）
- **対象プラン: 公式発表本文では「プラン・地域・ワークスペース設定により異なる。管理者向け制御はヘルプセンター参照」とのみ案内。具体的なプラン名は公式発表で未確認のため記事に書かない**
- **料金: プラグイン単体の料金は公式発表に記載なし＝UNCONFIRMED**（記事では「単体料金は公式発表では明示されていない」と明記し、無料・有料とも断定しない）
- アフィリエイト: OpenAIに提携プログラムなし（通常リンクのみ、PRカードなし）
- 掲載記事: chatgpt-for-marketing

## 追記 2026-12-21: Skydive Windows対応（OpenAI）
- 出典: https://openai.com/index/meet-skydive/ （OpenAI公式「Meet Skydive」、確認日 2026-12-21、監督が公式確認）
- 更新: 2026-12-18付の更新文で「Skydive is now available in the ChatGPT desktop app for Windows」と明記。Mac版（2026-12-14発表）に続くWindows対応
- 注意: 公式の更新文はWindows対応の追加のみ。Windows版の対象プラン・地域を改めて明示していない。Mac版発表時の対象は Pro（EEA・英国・スイスを除く全地域）と Business Premium（全世界）。記事ではWindows版の対象をMac版と同一と断定せず、その旨を明記する
- 二次情報で見かけた Windows の最低バージョン、Plus向け無料トライアル、Windows固有ショートカット等は公式発表本文で確認できていないため記事に書かない
- 既存確認済み（同公式ページ）: 従来のComputer Useより10倍超速い、応答はDefaultで17倍／Fastestで26倍、OSWorld 2.1で1タスク約2分（従来約11分、人間の中央値1.6時間）、利用枠を全てSkydiveに使った場合 Pro100=週5時間／Pro200=週10時間／Pro500 Default=週25時間・Fastest=週2.7時間／Business Premium=週5時間、画面画像・映像・マイク音声は保存されない、送信や完全削除の前に一時停止して確認を求める場合あり
- 料金: Skydive単体の追加料金なし（ChatGPT/Codexの利用枠から消費）。Proは月$100/$200/$500（既存FACTS）。JPYは UNCONFIRMED
- アフィリエイト: OpenAIに提携プログラムなし（通常リンクのみ、PRカードなし）
- 掲載記事: chatgpt-skydive-windows
