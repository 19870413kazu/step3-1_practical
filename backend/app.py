from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests
import json
from db_control import crud, mymodels

#追加課題
from fastapi import FastAPI, UploadFile, File   # ファイルアップロードを受け取るための型
import pandas as pd                              # CSVを扱うためにpandasを使用
from db_control import crud, mymodels            # DB操作の自作モジュールを読み込み



class Customer(BaseModel):
    customer_id: str
    customer_name: str
    age: int
    gender: str


app = FastAPI()

# CORSミドルウェアの設定
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def index():
    return {"message": "FastAPI top page!"}


@app.post("/customers")
def create_customer(customer: Customer):
    values = customer.dict()
    tmp = crud.myinsert(mymodels.Customers, values)
    result = crud.myselect(mymodels.Customers, values.get("customer_id"))

    if result:
        result_obj = json.loads(result)
        return result_obj if result_obj else None
    return None


@app.get("/customers")
def read_one_customer(customer_id: str = Query(...)):
    result = crud.myselect(mymodels.Customers, customer_id)
    if not result:
        raise HTTPException(status_code=404, detail="Customer not found")
    result_obj = json.loads(result)
    return result_obj[0] if result_obj else None


@app.get("/allcustomers")
def read_all_customer():
    result = crud.myselectAll(mymodels.Customers)
    # 結果がNoneの場合は空配列を返す
    if not result:
        return []
    # JSON文字列をPythonオブジェクトに変換
    return json.loads(result)


@app.put("/customers")
def update_customer(customer: Customer):
    values = customer.dict()
    values_original = values.copy()
    tmp = crud.myupdate(mymodels.Customers, values)
    result = crud.myselect(mymodels.Customers, values_original.get("customer_id"))
    if not result:
        raise HTTPException(status_code=404, detail="Customer not found")
    result_obj = json.loads(result)
    return result_obj[0] if result_obj else None


@app.delete("/customers")
def delete_customer(customer_id: str = Query(...)):
    result = crud.mydelete(mymodels.Customers, customer_id)
    if not result:
        raise HTTPException(status_code=404, detail="Customer not found")
    return {"customer_id": customer_id, "status": "deleted"}


@app.get("/fetchtest")
def fetchtest():
    response = requests.get('https://jsonplaceholder.typicode.com/users')
    return response.json()


#課題の追加
# -----------------------------
# 🆕 追加：CSV取り込みAPI
# -----------------------------
@app.post("/import_csv")
async def import_csv(file: UploadFile = File(...)):
    import traceback
    try:
        contents = await file.read()
        decoded = contents.decode("utf-8").splitlines()
        reader = csv.DictReader(decoded)

        added_count = 0
        skipped_count = 0

        for row in reader:
            print("DEBUG row:", row)  # ★ ここでCSV内容を確認

            # 必須列が存在するかチェック
            if not all(key in row for key in ["customer_id", "customer_name", "age", "gender"]):
                print("⚠️ ヘッダー不一致:", row)
                raise HTTPException(status_code=400, detail="CSVヘッダーが不正です")

            # ageが数値に変換できるかチェック
            try:
                age_val = int(row["age"])
            except Exception as e:
                print("⚠️ age変換エラー:", row["age"])
                raise HTTPException(status_code=400, detail=f"年齢の形式が不正です: {row['age']}")

            # ここまで正常ならINSERT実行
            values = {
                "customer_id": row["customer_id"],
                "customer_name": row["customer_name"],
                "age": age_val,
                "gender": row["gender"],
            }

            print("✅ INSERT準備:", values)
            # ここでDB登録処理を呼ぶ
            # crud.myinsert(mymodels.Customers, values)
            added_count += 1

        return {"status": "success", "message": f"{added_count}件を読み込みました"}

    except Exception as e:
        print("❌ 例外:", e)
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
