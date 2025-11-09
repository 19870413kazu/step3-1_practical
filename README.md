###更新###


# WEBアプリ開発手順書 ＆ デバッグログ

## 💻 WEBアプリ開発手順書

プロジェクト全体のセットアップからデプロイ準備、TIPSまでをまとめた手順書です。

---

### 1. 初期セットアップ

#### ① プロジェクトの準備

* プロジェクトフォルダをダウンロード・展開
* VS Codeでフォルダを開く

#### ② バックエンド (FastAPI) セットアップ

1.  `backend` ディレクトリに移動
2.  Python仮想環境作成: `python -m venv venv`
3.  仮想環境アクティブ化 (PowerShell): `.\venv\Scripts\Activate.ps1`
4.  依存関係インストール: `pip install -r requirements.txt`
5.  サーバー起動確認: `uvicorn app:app --reload --host 0.0.0.0 --port 8000`

#### ③ フロントエンド (Next.js) セットアップ

1.  新しいターミナルを開く
2.  `frontend` ディレクトリに移動
3.  pnpmインストール (未インストールの場合): `npm install -g pnpm`
4.  依存関係インストール: `pnpm install`
5.  開発サーバー起動: `pnpm dev`

---

### 2. 開発フロー

新機能（例：文字数カウント機能）を追加する際の基本的な流れです。

#### ① バックエンド開発 (app.py)

* `backend/app.py` に新しいエンドポイント（例: `/api/count`）を追加します。

```python
# 例：文字数カウント機能
@app.post("/api/count")
def count_characters (message: CountMessage):
    char_count = len(message.text)
    return {"count": char_count}
② フロントエンド開発 (page.jsx)
State追加: useState で入力値や結果を管理します。

JavaScript

const [countText, setCountText] = useState("");
const [countResult, setCountResult] = useState("");
API呼び出し関数追加: バックエンドと通信する関数を作成します。

JavaScript

const handleCountRequest = async () => {
  try {
    const response = await fetch('http://localhost:8000/api/count', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text: countText })
    });
    const data = await response.json();
    setCountResult(data.count.toString());
  } catch (error) {
    console.error('Error:', error);
  }
};
UI追加: JSXで入力欄やボタンを配置します。

JavaScript

<section>
  <h2>文字数カウント</h2>
  <input
    value={countText}
    onChange={(e) => setCountText(e.target.value)}
  />
  <button onClick={handleCountRequest}>送信</button>
  {countResult && <p>文字数: {countResult}</p>}
</section>
③ API動作確認
FastAPIサーバーが起動していることを確認し、 http://localhost:8000/docs でテスト実行します。

3. 開発環境起動
ターミナル1 (バックエンド):

Bash

cd backend
.\venv\Scripts\Activate.ps1
uvicorn app:app --reload --host 0.0.0.0 --port 8000
ターミナル2 (フロントエンド):

Bash

cd frontend
pnpm dev
※コード変更時の確認事項

バックエンド変更時:

--reload で自動再起動されるか確認

http://localhost:8000/docs でAPI仕様書が更新されているか確認

フロントエンド変更時:

Next.jsのホットリロードで自動更新されるか確認

ブラウザコンソールでエラーがないかチェック

4. 本番デプロイ準備
① 環境変数設定
app.py などで os.getenv を使い、本番URLを読み込めるようにします。

② CORS設定変更
app.py のCORS設定を、開発環境（http://localhost:3000）から本番環境（https://your-frontend-domain.com）のドメインに変更します。

③ ビルド確認
cd frontend して pnpm build が通るか確認します。

5. その他（エラー対処法・TIPS）
■ エラー対処法
CORSエラー: Access to fetch blocked by CORS policy

対処: app.py の allow_origins に http://localhost:3000 が含まれているか確認します。

Failed to fetch エラー: TypeError: Failed to fetch

対処: FastAPIサーバーが起動しているか確認します。

■ 開発効率化
ターミナル分割: VS Codeの統合ターミナルを活用します。

ホットリロード: コード変更時の自動反映を活用します。

API仕様書: FastAPIの自動生成ドキュメント（/docs）を活用します。

■ コード品質
命名規則: わかりやすい変数名・関数名を付けます。

コメント: 複雑な処理には適切なコメントを残します。

一貫性: 既存コードのスタイルに合わせます。