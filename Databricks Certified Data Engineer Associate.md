# Databricks Certified Data Engineer Associate 学習まとめ
---

## Databricksの基礎・アーキテクチャ

### コンピュートの種類
* **インタラクティブコンピュート**: 高速起動で開発・調査に最適。
* **ジョブコンピュート**: ジョブやパイプラインの実行専用コンピュート。
* **SQLウェアハウス**: SQLの高速実行に特化したコンピュート。
  * **Pro SQL Warehouse**: 顧客クラウドホストのSQLウェアハウス
* **クラシックコンピュート**: 従来のユーザー管理型コンピューティングリソース。
  * **スポットインスタンス**: 余剰キャパを安価に利用できるが予期せぬ中断の可能性がある。回復可能なバッチ処理に向き、コスト削減効果が高い。
  * **メモリ最適化**: 大規模データの結合やシャッフル時のインメモリ処理を確保し、ディスクスピルを抑えてパフォーマンスを改善するリソース種別。
  * **ストレージ最適化**: ローカルディスクのスループットや容量に特化したリソース種別。
  * **コンピュート最適化**: CPUコア数や計算性能の比率が高く、演算負荷の高い処理向けのリソース種別。
  * **GPU最適化**: 深層学習や並列計算などのGPU処理向けのリソース種別。
* **サーバーレスコンピュート**: インフラやスケーリング・サイズ管理をDatabricks側が抽象化・自動管理するコンピュート（[Databricks Free Edition](https://dbc-c3c62fbe-49e5.cloud.databricks.com/compute/serverless?o=7474657217046149) でも利用可能）。

### Delta Lake & Unity Catalog
* **Delta Lake**: Databricksが開発したオープンソースのデータレイクストレージレイヤー。Parquetファイルにトランザクションログ（`_delta_log`）を組み合わせることで、ACIDトランザクションやタイムトラベルを実現する（DatabricksはDelta Lakeを備えたPaaS）。
* **Unity Catalog**: Databricksの統合ガバナンス機能。Delta Lakeや各種オブジェクトのアクセス制御・ガバナンスをつかさどる。

### 外部ストレージ接続（AWS S3等）
* **自動セットアップ**: IAM権限の委譲を利用した自動構成。
* **手動セットアップ**: [S3外部ロケーションの手動セットアップ手順](https://docs.databricks.com/aws/ja/connect/unity-catalog/cloud-storage/s3/s3-external-location-manual)に沿った設定。

### Job と Pipeline の違い
* **Pipeline（Lakeflow Spark Declarative Pipelines / DLT）**:
  * 最大の特色は**マテリアライズドビュー（マテビュー）**と**宣言的ストリーミングテーブル**。
  * 静的解析による自動的な差分連携。明示的な実行順序の指定が不要。マテビューの自動更新設定も可能。
* **Job**:
  * 実行順序の制御、複雑なエラーハンドリング、夜間バッチ処理などに向いている。

### Gitフォルダーの特性
* ブランチ作成・管理が可能（競合発生時は手動解消が必要）。ノートブックやスクリプトの単体管理に向く。
* ワークスペースのGitフォルダーは作業用（リモートGitとやり取りする場所）であり、デプロイ先・成果物管理には **DABs（Asset Bundles）** を利用するのが基本。
* **制限事項**: Gitフォルダー上ではブランチの削除やプルリクエスト（PR）の作成ができないため、リモートリポジトリ側で実行する必要がある。

---

## ストレージ・データ管理・ガバナンス

### ファイル最適化 (`OPTIMIZE`, `VACUUM`) と予測最適化
* **`OPTIMIZE`**: 細切れになった小さなParquetファイルをまとめ直してパフォーマンスを向上させる。
* **`VACUUM`**: 不要になった古いファイルの実体を物理削除してストレージを整理する（Time Travel可能な期間が縮小するので注意）。
  * *運用フロー*: まず `OPTIMIZE` でファイルをまとめ、一定期間経過後に `VACUUM` を実行する。
* **予測最適化（Predictive Optimization）**:
  * ワークロードの特性を分析し、自動で最適化を実施する機能（Auto VACUUM, Auto OPTIMIZE, Auto ANALYZE, Auto Liquid Clustering）。

### パーティショニングとLiquid Clustering
* **パーティショニング**: 列の値ごとにフォルダを分割して格納し、クエリ時に必要なフォルダのみスキャンすることで高速化する。
  * 1TB未満の少量データでは非推奨。データスキュー（偏り）が発生するリスクがある。
* **Liquid Clustering**: 新規テーブルでの利用が推奨されている最新のクラスタリング方式。

### データ管理・昇格構文
* **外部テーブルを管理テーブルへ昇格**:
  ```sql
  ALTER TABLE xxx SET MANAGED;
  ```
* **CTAS（CREATE TABLE AS SELECT）**:
  * クエリ結果からスキーマを自動推論し、データを投入してテーブルを作成する構文。

SET MANAGEDによる昇格には下記の利点がある。
1. `ALTER TABLE UNSET MANAGED`でロールバックすることができる
2. 昇格後に、直接元のストレージを参照していた処理は自動でマネージドテーブルにリダイレクトされる


### カラムマスク（Column Masks）
クエリ実行時のユーザー・グループ条件に応じて列の値を動的にマスクする。実体にはSQLのユーザー定義関数（UDF）を使用する。

1. **ABAC（Attribute-Based Access Control）ポリシー方式**
   * タグ（例: `pii=credit_card`）やグループ条件をもとにポリシーを定義し、複数・新規テーブルの対象列へ一括適用する。
   ```sql
   CREATE POLICY banking_policy ON SCHEMA bank.safebox --スコープの指定
   COLUMN MASK bank.safebox.mask_card -- UDFの指定
   TO financial_analysts EXCEPT admins --対象グループの指定
   FOR TABLES
   MATCH COLUMNS hasTagValue('pii', 'credit_card') AS cc --条件マッチするカラムを探索し、エイリアス「cc」を付与
   ON COLUMN cc; --ccをマスク対象に指定
   ```
2. **テーブル／列単位の直接適用方式**
   * 個別テーブルの列に対して `MASK` 句や `ALTER TABLE` で直接マスク用UDFを紐づける。
   ```sql
   CREATE TABLE bank.safebox.customers (
     id BIGINT,
     email STRING MASK bank.safebox.mask_email
   );

   ALTER TABLE bank.safebox.customers
   ALTER COLUMN email SET MASK bank.safebox.mask_email;
   ```
3. **マスク用UDFの例（メールアドレスの部分マスク）**
   ```sql
   CREATE OR REPLACE FUNCTION bank.safebox.mask_email(email STRING)
   RETURNS STRING
   RETURN CASE
     WHEN is_account_group_member('admins') THEN email
     WHEN email IS NULL THEN NULL
     WHEN contains(email, '@') THEN CONCAT(
       LEFT(split_part(email, '@', 1), 2),
       '****@',
       split_part(email, '@', 2)
     )
     ELSE '****'
   END;
   ```

---

### 行フィルター／行レベルのマスク（Row Filters）
クエリ実行時のユーザー・グループ条件や行の値に応じて、閲覧可能な行（`TRUE` を返す行）を動的に絞り込む。実体には `BOOLEAN` を返すSQLのユーザー定義関数（UDF）を使用する。

1. **行フィルター用UDFの例（特定グループは全件、それ以外は `US` リージョンのみ）**
   ```sql
   CREATE OR REPLACE FUNCTION bank.safebox.us_filter(region STRING)
   RETURNS BOOLEAN
   RETURN IF(is_account_group_member('finance_team'), true, region = 'US');
   ```
2. **ABAC（Attribute-Based Access Control）ポリシーへのアタッチ**
   * タグ（例: `governance=region`）に一致する列を `MATCH COLUMNS` で捉え、`USING COLUMNS` 経由でUDFの引数に渡して行フィルターポリシーを適用する。
   ```sql
   CREATE POLICY region_row_policy ON SCHEMA bank.safebox --スコープの指定
   ROW FILTER bank.safebox.us_filter --BOOLEANを返すUDFの指定
   TO ALL EXCEPT admins --対象グループの指定
   FOR TABLES
   MATCH COLUMNS hasTagValue('governance', 'region') AS reg_col --条件マッチするカラムを探索し、エイリアス「reg_col」を付与
   USING COLUMNS (reg_col); --UDFの引数へ列を渡す
   ```
3. **テーブル単位の直接適用方式（参考）**
   * 個別テーブルに対して `ROW FILTER` 句や `ALTER TABLE` で直接UDFを紐づける。
   ```sql
   CREATE TABLE bank.safebox.transactions (
     id BIGINT,
     region STRING
   )
   ROW FILTER bank.safebox.us_filter ON (region);

   ALTER TABLE bank.safebox.transactions
   SET ROW FILTER bank.safebox.us_filter ON (region);
   ```


### メタデータ抽出コマンド

#### 変更履歴の確認

```sql
DESCRIBE HISTORY <table_name>;
```

#### 拡張メタデータの表示

```sql
DESCRIBE EXTENDED <table_name>;
```

#### テーブル状態の表示

```sql
DESCRIBE DETAIL <table_name>;
```

#### タイムトラベル

```sql
SELECT * FROM <table_name> VERSION AS OF <version_number>;
```

#### スキーマ情報の取得

```sql
DESCRIBE DATABASE <database_name>;
```

#### dataframeの統計情報取り出し

countやmaxなどを数値列や文字列から取り出す
```python
df.describe()
```

describe()の項目に加えて、四分位数を自動的に算出。さらに引数で統計指標を絞れる。
```
df.summary()
df.summay("count", "50%", "95%")
```


## データ取り込み・ETL構文と実装例

### ファイル読み込みとAuto Loader (`cloudFiles`)
* **バッチ取り込み (`COPY INTO`)**:
  ```sql
  COPY INTO table FROM storage
  FILEFORMAT = CSV
  FORMAT_OPTION = ('header' = 'true')
  COPY_OPTION = ('force' = 'true');
  ```
* **Auto Loader（ストリーミングファイル取り込み）**:
  クラウドストレージに届いたファイルを重複なく取り込む機能。
  ```python
  spark.readStream \
        .format("cloudFiles") \
        .option("cloudFiles.format", "json") \
        .option("cloudFiles.inferColumnTypes", "true") \
        .load(orderLocation) \
      .writeStream \
        .option("checkpointLocation", checkpointPath) \
        .table("uncleanedOrders")
  ```
* **スキーマ進化（Schema Evolution）のモード**:
  * `rescue`: スキーマを固定し、予期しない列をレスキュー列に格納して継続
  * `addNewColumns`: スキーマを自動拡張して列を追加 ※pipelineは一度失敗するとのこと、再開で正常に動作する
  * `failOnNewColumns`: 新規列検知時にストリームを失敗させる
  * `none`: スキーマ進化無効（更新検知で例外）

### ストリーミングテーブルと制約 (`EXPECT`)
* SQLによる宣言的構築：
  ```sql
  CREATE OR REFRESH STREAMING TABLE bronze_events (
    CONSTRAINT valid_id EXPECT (id IS NOT NULL) ON VIOLATION DROP ROW
  )
  AS SELECT *
  FROM STREAM read_files('/Volumes/catalog/schema/volume/path', format => 'csv');
  ```
  * *制約違反時の挙動*: デフォルト（警告のみ）、`DROP ROW`（行破棄＋ログ）、`FAIL UPDATE`（パイプライン全体を失敗）
* Pythonデコレーターによる構築：
  ```python
  from pyspark import pipelines as dp

  @dp.table
  @dp.expect_or_drop("recent_transaction", "transaction_data >= '2025-01-01'")
  @dp.expect_or_drop("valid_transaction", "transaction_id IS NOT NULL")
  def silver_sales():
    return spark.readStream("bronze_sales")
  ```
  * **その他の主なExpectationデコレーター（`pyspark.pipelines` / `dp`）***:
    * `@dp.expect(name, constraint)`: 単一ルールを評価し、違反レコードもターゲットへ書き込みつつ違反メトリクスを記録（デフォルトの警告相当）
    * `@dp.expect_or_fail(name, constraint)`: 単一ルール違反時にパイプライン／更新を失敗（停止）させる
    * `@dp.expect_all(expectations_dict)`: 辞書で指定した複数ルールを一括適用し、違反レコードも保持しつつメトリクスを記録
    * `@dp.expect_all_or_drop(expectations_dict)`: 辞書で指定した複数ルールを一括適用し、違反レコードを除外（ドロップ）
    * `@dp.expect_all_or_fail(expectations_dict)`: 辞書で指定した複数ルールを一括適用し、違反発生時にパイプライン／更新を失敗させる

※デコレーターのallは辞書形式で羅列した制約を全て適用する意味。SQL含め制約はデフォでwarningのみ。

### kafkaストリームの読み込み

```python
eventsStream = (spark.readStream
                    .format("kafka")
                    .option("kafka.bootstrap.servers", "host:port")
                    .option("subscribe", "events_topic")
                    .option("startingOffsets", "latest")
                    .load()
                )
```

### JSONデータのコピー

```sql
COPY INTO target_table
FROM 'abfss://logs@staging.dfs.core.windows.net/'
FILEFORMAT = JSON
FORMAT_OPTIONS ('modifiedAfter' = 'ts');
```

### Volumeの活用
Volumeに保存したファイルへ直接クエリを実行できる：
```sql
SELECT * FROM json
'/Volumes/<catalog_name>/<schema_name>/<volume_name>/<file_path>';
```

### 外部DB・JDBC接続（PySpark）
SparkのJVMベースのJDBC機構を利用してPySparkから外部DBへ接続：
```python
jdbc_url = "jdbc:postgresql://db-host:5432/finance"
props = {"user": "<user_name>", "password": "<password>", "driver": "org.postgresql.Driver"}

df = spark.read.jdbc(url=jdbc_url, table="main.accounts", properties=props)
df.write.mode("overwrite").saveAsTable("finance.main.accounts")
```

### SCD Type 2 の実装
* ストリーミング処理: `APPLY CHANGES`
* バッチ処理: `MERGE INTO`

### DataFrame操作・SQL便利機能
* **`df.summary()`**: 平均・最大・最小などの統計データを出力（引数指定で特定列のみも可）。
* **Null安全な等価演算子 (`<=>`)**: PostgreSQL の `IS NOT DISTINCT FROM` に相当。
  ```sql
  SELECT * FROM xxx WHERE id <=> NULL;
  ```
* **Null安全なキャスト (`TRY_CASE()`)**: 安全に型変換を行う。
* **権限付与 (`GRANT`)**:
  ```sql
  GRANT :privilege_name ON :table_name TO :role_name;
  ```
* **ジョブ間パラメータ共有**:
  * 上流タスクで設定: `dbutils.jobs.taskValues.set("変数名", value)`

### Lakeflow Spark Declarative Pipelines（SDP / 旧DLT）の Expectation 書き方メモ

パイプライン定義内でデータ品質条件（Expectation）を宣言する際の SQL / PySpark 両方の記述パターン。

* `expect`：違反行もターゲットへ書き込む（警告相当・メトリクス記録）
* `expect_or_drop`：違反行をターゲット書き込み前に除外する
* `expect_or_fail`：違反発生時にパイプライン更新を失敗させる
* （参考）`expect_or_warn` は有効な Expectation 関数ではない


#### SQL での書き方

ストリーミングテーブルやマテリアライズドビューの定義内に `CONSTRAINT ... EXPECT (...)` を記述する。

```sql
CREATE OR REFRESH STREAMING TABLE orders_cleaned (
  CONSTRAINT valid_order_id EXPECT (order_id IS NOT NULL),
  CONSTRAINT valid_amount EXPECT (amount > 0) ON VIOLATION DROP ROW,
  CONSTRAINT valid_currency EXPECT (currency IN ('JPY', 'USD')) ON VIOLATION FAIL UPDATE
)
AS
SELECT
  order_id,
  amount,
  currency
FROM STREAM(raw_orders);
```

* 違反アクションを指定しない（`EXPECT (...)` のみ）：違反行もターゲットへ出力し、違反件数を記録
* `ON VIOLATION DROP ROW`：違反行をドロップ
* `ON VIOLATION FAIL UPDATE`：違反時に更新を失敗


#### PySpark（Python）での書き方

パイプライン用デコレータ（`dp` / 旧 `dlt`）を使って、テーブル定義関数に Expectation デコレータを付与する。

```python
from pyspark import pipelines as dp
from pyspark.sql import functions as F


@dp.table(name="orders_cleaned")
@dp.expect("valid_order_id", "order_id IS NOT NULL")
@dp.expect_or_drop("valid_amount", "amount > 0")
@dp.expect_or_fail("valid_currency", "currency IN ('JPY', 'USD')")
def orders_cleaned():
    return (
        spark.readStream.table("raw_orders")
        .select("order_id", "amount", "currency")
    )
```

* 複数ルールを指定する場合は、デコレータを複数行重ねて付与する
* 旧 Delta Live Tables（`dlt`）スタイルで書かれているコードでは `dlt.expect` / `dlt.expect_or_drop` / `dlt.expect_or_fail` として登場することもある

---

## パフォーマンスチューニングとトラブルシューティング

### AQE (Adaptive Query Execution)
クエリ実行中に動的に実行計画を修正する機能。主な4機能：
1. **ソート・マージ結合をブロードキャスト・ハッシュ結合へ動的変更**:
   * *ソート・マージ結合*: 両テーブルを結合キーでソートして突合せる。大規模データ向けで安定しているがシャッフルが発生し低速。
   * *ブロードキャスト・ハッシュ結合*: 小さいテーブルを全ワーカーに複製して結合。高速だがメモリ負荷が高い。
2. **シャッフル交換後のパーティション動的統合**
3. **スキューされたタスクの均等再分配**
4. **空のリレーションの動的検知**

### データスキュー対策
* **Repartitioning**: パーティション数を増やしてデータを細分化し、特定ワーカーへの負荷集中を防ぐ。
* **Salting**: 偏りのあるキー（例: ユーザーID `101`）にプレフィックス等を付与して複数キー（`A_101`, `B_101` 等）に分散処理させる。

---

## Databricks Asset Bundles (DABs) と CI/CD

### Databricksの認証方法まとめ

Databricks CLI や SDK、Declarative Automation Bundles（旧 Databricks Asset Bundles / DABs）などでワークスペースやアカウントへ接続する際は、**Databricks 統合認証（Databricks Unified Authentication）**の仕組みに基づき、認証方式に応じて環境変数や構成プロファイルを設定する。

#### 主な認証方式

1. **PAT（Personal Access Token）認証**
   * ユーザー個人に紐づくトークンを用いた認証方式。
   * ローカル環境からの手動操作や簡易的な検証などで使われることがあるが、有効期限管理や退職・権限変更時の失効リスクがあるため、本番や CI/CD での利用は非推奨。
   * 代表的な環境変数：
     * `DATABRICKS_HOST`（対象ワークスペースの URL）
     * `DATABRICKS_TOKEN`（PAT）

2. **OAuth U2M（User-to-Machine）認証**
   * ブラウザや IDE（VS Code の Databricks 拡張機能など）を通じた対話的なユーザー認証フロー。
   * 静的トークンを手動管理せずに済み、アクセストークンは必要に応じて自動更新される。
   * ユーザー単位の認証では、PAT よりもセキュリティ面で推奨される。

3. **OAuth M2M（Machine-to-Machine：Service Principal + Client ID / Secret）**
   * サービスプリンシパル（SPN）とクライアントシークレットを用いた自動処理・CI/CD 向け認証。
   * 代表的な環境変数：
     * `DATABRICKS_HOST`
     * `DATABRICKS_CLIENT_ID`
     * `DATABRICKS_CLIENT_SECRET`

4. **OAuth トークンフェデレーション（OIDC / Workload Identity Federation）**
   * GitHub Actions などの外部 ID プロバイダ（IdP）が発行する短命 OIDC トークンを、Databricks 側のフェデレーションポリシーと連携してアクセストークンへ交換する方式。
   * 長期的なシークレットや PAT を外部 CI/CD 側に保持・ローテーションする必要がなく、CI/CD における現在の推奨アプローチの一つ。

---

### ローカル・CI/CD での使い分けイメージ

```text
- ローカル開発（対話操作・VS Code拡張など）:
  OAuth U2M 中心（必要に応じてプロファイルや環境変数で切り替え）

- ローカルから PAT で DABs をデプロイする検証ケース:
  DATABRICKS_HOST と DATABRICKS_TOKEN をシェル環境変数に設定

- CI/CD（GitHub Actions など）:
  Service Principal を利用し、OIDC（トークンフェデレーション）または OAuth M2M を採用
```

### 基本ファイル構成
* `./databricks.yml`: ターゲット環境やバンドル全体の設定
* `./resources/*.yml`: ジョブやパイプラインなどのリソース定義
* `./src/`: PythonスクリプトやSQLファイルなどのソースコード

### `databricks.yml` 記述例
```yaml
bundle:
  name: test_bundle
  uuid: fb9740e4-11a3-4774-ade0-9f9d04f7c429

variables:
  schema_name:
    description: xxx
    default: demo_schema

include:
  - resources/*.yml

target:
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

### ジョブ定義ファイル (`resources/job.yml`) の例
```yaml
resources:
  jobs:
    analytics-job:
      name: analytics-job

      tasks:
        - task_key: ingest_task
          notebook_task:
            notebook_path: ./src/ingest.py
            base_parameters:
              env: ${bundle.target}
          job_cluster_key: default_job_cluster

        - task_key: transform_task
          depends_on:
            - task_key: ingest_task
          notebook_task:
            notebook_path: ./src/transform.py
          job_cluster_key: default_job_cluster

      job_clusters:
        - job_cluster_key: default_job_cluster
          new_cluster:
            spark_version: 15.4.x-scala2.12
            node_type_id: i3.xlarge
            num_workers: 2

      schedule:
        quartz_cron_expression: "0 0 2 * * ?"
        timezone_id: Asia/Tokyo
        pause_status: UNPAUSED

      email_notifications:
        on_failure:
          - data-eng-alerts@example.com

      permissions:
        - group_name: devops-team
          level: CAN_MANAGE
        - group_name: qa-team
          level: CAN_VIEW
```

### DABs コマンドと運用上の注意
* `databricks bundle deploy`: 指定ワークスペースへデプロイ
* `databricks bundle run`: デプロイ済みジョブの起動
* `databricks bundle validate`: 静的構文チェック
* `databricks bundle test`: ワークスペース上でのテスト実行（事前に `deploy` が必要）
* `databricks bundle deploy -t prod --fail-on-active-runs`: ジョブ実行中のデプロイを失敗させるオプション（実行中のホットデプロイ衝突を防ぐ）
* `databricks bundle generate job --existing-job-id <job_id> --bind`: 既存のDatabricksジョブを持ってくる
