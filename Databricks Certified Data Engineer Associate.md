# Databricks Certified Data Engineer Associate 学習まとめ

## 1. 学習タスク・TODO
- [ ] DABsでJOBを構築する
  - [ ] FLのハンズオンまとめを実施
  - [ ] GitHub Actionsを作ってみる
  - [ ] 失敗したジョブの `Repair` 機能を試す
- [ ] DABsでパイプラインを構築し、マテリアライズドビューとストリーミングテーブルを作成する
- [ ] Auto CDC の機能について学習する
- [ ] ABACによるカラムマスクの実装
- [ ] DataFrameのメソッド調査 (`df.summary()`, `df.dropDuplicates` など)
- [ ] Unity Catalog Lineage（リネージ）の確認
- [ ] 外部DBへの接続（MTのコードを確認し、JDBCを利用しているか確認）
- [ ] Lakeflow ConnectでSalesforceと接続する
- [ ] 分散処理におけるワーカー間のデータやり取り（Sort Merge Join, Broadcast Hash Join, シャッフルなど）の仕組みを説明できるようにする

---

## 2. Databricksの基礎・アーキテクチャ

### コンピュートの種類
* **インタラクティブコンピュート**: 高速起動で開発・調査に最適。
* **ジョブコンピュート**: ジョブやパイプラインの実行専用コンピュート。
* **SQLウェアハウス**: SQLの高速実行に特化したコンピュート。
* **クラシックコンピュート**: 従来のユーザー管理型コンピューティングリソース。
  * **スポットインスタンス**: 余剰キャパを安価に利用できるが予期せぬ中断の可能性がある。回復可能なバッチ処理に向き、コスト削減効果が高い。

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

## 3. ストレージ・データ管理・ガバナンス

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

### カラムマスク（Column Masks）
クエリ実行時のユーザー・グループ条件に応じて列の値を動的にマスクする。実体にはSQLのユーザー定義関数（UDF）を使用する。

1. **ABAC（Attribute-Based Access Control）ポリシー方式**
   * タグ（例: `pii=credit_card`）やグループ条件をもとにポリシーを定義し、複数・新規テーブルの対象列へ一括適用する。
   ```sql
   CREATE POLICY banking_policy ON SCHEMA bank.safebox
   COLUMN MASK bank.safebox.mask_card
   TO financial_analysts EXCEPT admins
   FOR TABLES
   MATCH COLUMNS hasTagValue('pii', 'credit_card') AS cc
   ON COLUMN cc;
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

## 4. データ取り込み・ETL構文と実装例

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
  * `addNewColumns`: スキーマを自動拡張して列を追加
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

---

## 5. パフォーマンスチューニングとトラブルシューティング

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

## 6. Databricks Asset Bundles (DABs) と CI/CD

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
