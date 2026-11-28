# Databricks Certified Data Engineer Associate 学習

## TODO

- Auto CDC の機能について勉強
- Job と Pipeline の具体的な違いについて勉強

---

## 基礎知識

### コンピュートの種類
- **インタラクティブコンピュート**: 高速起動でサクッとつかえる
- **ジョブコンピュート**: ジョブやパイプラインを実行するためのコンピュート
- **SQLウェアハウス**: SQLの高速実行に特化したコンピュート

### Delta Table のパーティショニング
- Delta Table にも PostgreSQL に似たパーティションを設定可能。
- 指定したカラムの値の分類に沿ってフォルダ分けして格納し、検索時はそれぞれのフォルダを検索する。
  - 上手く使えば必要なファイルだけにアクセスできるため処理が高速化する。
  - 一方で、カラムの値に偏りがあるような場合（Data Skew）、JOIN や GROUP BY などのシャッフル処理が遅くなる可能性がある。
- Databricks では少量データ（1TB未満）のパーティショニングは推奨されていない。
- 新規テーブルには **Liquid Clustering** の利用が推奨されている。

### Databricks と外部ストレージの接続
- **自動セットアップ**
  - [自動セットアップの方法](https://docs.databricks.com/aws/ja/connect/unity-catalog/cloud-storage/s3/automatedsetups3)
  - [IAM権限の委譲](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies-temporary-delegation.html)
- **手動セットアップ**
  - [手動セットアップの方法](https://docs.databricks.com/aws/ja/connect/unity-catalog/cloud-storage/s3/s3-external-location-manual)

### Job と Pipeline の違い
- それぞれ様々な機能があるが、Pipeline の最大の特色はマテリアライズドビュー（マテビュー）と宣言的ストリーミングテーブルである点。
- 単純にマテビューやストリーミングテーブルを宣言的に作成しておくだけで、Pipeline が静的解析を行い差分連携を行ってくれる。
  - いちいち実行順序を指定したりする必要がない。
- 一方で、実行順序の制限や複雑なエラー処理、夜間バッチなどは **Job** が向いている。

### VACUUM
- Delta Table にも `VACUUM` が存在する。
- 実態は Parquet ファイルの整理であり、ファイル整理により Time Travel が失われる。
- マネージドによる Auto Vacuum が行われるほか、`VACUUM table_name` で能動的な実行も可能。

---

## 構文・実装例

### 1. データマスク
ユーザーグループと関数を使用してデータマスクを実行する例：

```sql
-- doctorsグループにだけ項目が見えるようにする関数
CREATE FUNCTION not_doctor_mask(val STRING)
RETURNS STRING
RETURN
CASE
  WHEN is_account_group_member('doctors') THEN val
  ELSE 'CONFIDENTIAL'
END;

-- VIEWで関数を利用することでマスクする
CREATE VIEW patient_masked_view AS
SELECT id, not_doctor_mask(name) FROM patient_records;
```

### 2. 管理テーブルへの昇格
外部テーブルを管理テーブルに昇格させる ALTER 文（引っかかりやすいので注意）：

```sql
ALTER TABLE xxx SET MANAGED;
```

### 3. `df.summary()` 関数
平均値、最大値、最小値など一通りの統計データを出力する関数。引数でカラムを指定する（引数が空の場合は全カラムの統計情報を出力）。

### 4. ストリームファイルの読み書き
専用の API を利用したストリーミング処理：

```python
spark.readStream \
      .format("cloudFiles") \
      .option("cloudFiles.format", "json") \
      .load(orderLocation) \
    .writeStream \
      .option("checkpointLocation", checkpointPath) \
      .table("uncleanedOrders")
```

### 5. 権限付与の SQL
```sql
GRANT :privilege_name ON :table_name TO :role_name;
```

### 6. Null 安全な等価演算子
Databricks には Null 安全な等価演算子が存在する（PostgreSQL の `IS NOT DISTINCT FROM` に相当）：

```sql
SELECT * FROM xxx WHERE id <=> NULL;
```

### 7. バッチファイル取り込み (`COPY INTO`)
```sql
COPY INTO table FROM storage
FILEFORMAT = CSV
FORMAT_OPTION = ('header' = 'true')
COPY_OPTION = ('force' = 'true');
```

### 8. ストリーミングファイル取り込み（ストリーミングテーブル）
```sql
CREATE OR REFRESH STREAMING TABLE xxx
AS SELECT * FROM STREAM(xxx);
```

### 9. SCD Type 2 の構築
- ストリーミング処理の場合：`APPLY CHANGES`
- バッチ処理の場合：`MERGE INTO`

---

## Databricks Asset Bundles (DABs)

### 基本ファイル構成
- `./databricks.yml`: リリースターゲットなどの DABs の基本設定を記載
- `./resources/xx.job.yml`, `xx.pipeline.yml`: ジョブや ETL パイプラインの定義を記載
- `./src`: SQLファイル、Pythonファイル、パイプラインの処理などのソースコードを記載

### `databricks.yml` の記述例
```yaml
bundle: # bundleの基本情報
  name: test_bundle
  uuid: fb9740e4-11a3-4774-ade0-9f9d04f7c429

variables: # bundle内で使える変数定義
  schema_name:
    description: xxx
    default: demo_schema

include: # resourceセクションで直接job定義も書けるが、resources配下に分けてincludeする方がスマート
  - resources/*.yml

target: # deploy設定を環境ごとに記載
  dev:
    mode: development
    default: true
    workspace:
      host: https://abcd.com
    variables:
      schema_name: dev_schema
  prod:
    mode: production
    host: https://xyz.com
    variables:
      schema_name: prod_schema
```

### DABs コマンド
※実態は Databricks CLI のサブコマンド群
- `databricks bundle deploy`: 指定のワークスペースにデプロイ
- `databricks bundle run`: 指定のワークスペースにデプロイされているジョブを起動
- `databricks bundle validate`: 静的構文チェック
- `databricks bundle test`: ワークスペースでテストを実行
  - `test` はワークスペースで実行されるため、事前に `deploy` が必要。
  - そのため、静的構文チェック → ローカルでの `pytest` などの実行フローが推奨される（CI/CDに必須ではない）。
