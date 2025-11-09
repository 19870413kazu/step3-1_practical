"use client";
import { useState } from "react";

export default function ImportCsvPage() {
  const [file, setFile] = useState(null);
  const [message, setMessage] = useState("");
  const [dragActive, setDragActive] = useState(false);

  // ドラッグエリアに入ったとき
  const handleDragEnter = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(true);
  };

  // ドラッグエリアから出たとき
  const handleDragLeave = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);
  };

  // ファイルをドロップしたとき
  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      setFile(e.dataTransfer.files[0]);
    }
  };

  // ファイル選択
  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
  };

  // アップロード処理
  const handleUpload = async () => {
    if (!file) {
      alert("CSVファイルを選択してください");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await fetch(
        process.env.NEXT_PUBLIC_API_ENDPOINT + "/import_csv",
        {
          method: "POST",
          body: formData,
        }
      );
      if (!res.ok) throw new Error("アップロードに失敗しました");

      const data = await res.json();
      setMessage(
        `✅ ${data.message}（追加: ${data.added} / スキップ: ${data.skipped}）`
      );
    } catch (err) {
      setMessage("❌ エラー: " + err.message);
    }
  };

  return (
    <div className="flex flex-col items-center p-8">
      <h1 className="text-2xl font-bold mb-4">📂 CSV取込み</h1>

      <div
        onDragEnter={handleDragEnter}
        onDragLeave={handleDragLeave}
        onDragOver={(e) => e.preventDefault()}
        onDrop={handleDrop}
        className={`w-96 h-40 border-4 border-dashed rounded-xl flex flex-col items-center justify-center text-gray-500 ${
          dragActive ? "bg-blue-100 border-blue-400" : "bg-gray-50"
        }`}
      >
        {file ? (
          <p className="text-blue-700 font-semibold">{file.name}</p>
        ) : (
          <p>ここにCSVをドラッグまたはクリックで選択</p>
        )}
        <input
          type="file"
          accept=".csv"
          onChange={handleFileChange}
          className="hidden"
          id="fileInput"
        />
      </div>

      <button
        onClick={handleUpload}
        className="btn btn-primary mt-6 text-lg px-6 py-2"
      >
        アップロード
      </button>

      {message && (
        <div className="mt-6 bg-gray-100 text-gray-800 p-4 rounded-md">
          {message}
        </div>
      )}
    </div>
  );
}
