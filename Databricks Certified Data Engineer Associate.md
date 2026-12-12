# Databricks Certified Data Engineer Associate 学習

## TODO

- [ ] DABsでJOBを構築する
  - [ ] FLのハンズオンまとめを実施
  - [ ] github actionを作ってみると良い
- [ ] DABsでpipelineを構築してマテビューとストリーミングテーブルを作る
- [ ] Auto CDC の機能について勉強
- [ ] ABACによるカラムマスク
- [ ] dataframeのメソッド調査
  - [ ] df.dropDuplicates
- [ ] Unity Catalog Lineage
- [ ] 外部DBへの接続
  - [ ] MTのコードを確認してJDBCを利用しているか確認
- [ ] Lakeflow ConnectでSalesforceとつなげてみる
- [ ] sort merge, broad cast join, シャッフルなど分散処理におけるクエリ実行におけるワーカー間のデータのやりとりについて説明できるようになる


---

## 基礎知識

### コンピュートの種類
- **インタラクティブコンピュート**: 高速起動でサクッとつかえる
- **ジョブコンピュート**: ジョブやパイプラインを実行するためのコンピュート
- **SQLウェアハウス**: SQLの高速実行に特化したコンピュート

### Delta Lake
- Delta LakeとはDatabricks社が開発したデータレイクをマウントするOSS
  - parquitにトランザクションログ（`_delta_log`）を組み合わせてトランザクションやタイムトラベルを実現する
- DatabricksはDelta Lakeを備えたPaaS
- Unity CatalogはDatabircksの一機能で、Delta Lakeのガバナンスをつかさどる機能

### Databricks と外部ストレージの接続
- **自動セットアップ**
  - [自動セットアップの方法](https://docs.databricks.com/aws/ja/connect/unity-catalog/cloud-storage/s3/automatedsetups3)
  - [IAM権限の委譲](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies-temporary-delegation.html)
- **手動セットアップ**
  - [手動セットアップの方法](https://docs.databricks.com/aws/ja/connect/unity-catalog/cloud-storage/s3/s3-external-location-manual)

### Job と Pipeline の違い
- それぞれ様々な機能があるが、Pipeline の最大の特色はマテリアライズドビュー（マテビュー）と宣言的ストリーミングテーブルである点。
- 単純にマテビューやストリーミングテーブルを宣言的に作成しておくだけで、Pipeline が静的解析を行い差分連携を行ってくれる。
  - マテビューもRefresh不要で更新される設定ができる
  - いちいち実行順序を指定したりする必要がない。
- 一方で、実行順序の制限や複雑なエラー処理、夜間バッチなどは **Job** が向いている。

### Git folder
- ブランチ作成・管理ができるため、組み込みのノートブック履歴より本格的な開発に向く（競合の自動解決はなく手動解消が必要）
- ノートブックやスクリプトのソース指定は可能だが、同期状態やジョブ／パイプライン定義まで一括管理するなら DABs（Asset Bundles）が基本
- ワークスペースの Git フォルダーはリモート Git とやり取りする作業場所に近い位置づけで、デプロイ先・成果物置き場とは切り分けて扱うと事故を防ぎやすい
- リポジトリや認証情報はユーザー側で用意し、本番やチーム開発では自前 Git ＋ DABs ＋ CI/CD を中心に運用するのが一般的

### VACUUMとOPTIMIZE
- Delta Table にも `VACUUM` が存在する。
  - 実態は Parquet ファイルの整理であり、ファイル整理により Time Travel が失われる。
  - マネージドによる Auto Vacuum が行われるほか、`VACUUM table_name` で能動的な実行も可能。
- `OPTIMIZE`はFileをまとめなおす。細切れになったファイルをまとめる。
- まずは`OPTIMIZE`してファイル整理⇒ある程度たったら`VACUUMN`という流れになる

### カラムマスク（Column Masks）

Databricks Unity Catalog では、クエリ実行時のユーザー／グループ条件に応じて列の値を動的にマスクできる。マスク処理の実体には SQL の **UDF（User Defined Function）** を利用する。

設定・適用のアプローチは大きく **2種類** に分けられる。

#### 1. ABAC（Attribute-Based Access Control）ポリシーで適用する方式
* タグ（例：`pii=credit_card`）などの属性条件や、対象・除外グループ（`TO` / `EXCEPT`）をもとにポリシーを定義して適用する
* スキーマ配下や複数テーブル・新規テーブルに対しても、条件に合致する列へまとめて適用しやすい
* UI（カタログエクスプローラー の「ポリシー」→「新しいポリシー」）からも SQL（`CREATE POLICY`）からも設定可能

```sql
-- ABACポリシーの例（スキーマ配下テーブルの pii=credit_card 列にマスク適用）
CREATE POLICY banking_policy ON SCHEMA bank.safebox
COLUMN MASK bank.safebox.mask_card
TO financial_analysts EXCEPT admins
FOR TABLES
MATCH COLUMNS hasTagValue('pii', 'credit_card') AS cc
ON COLUMN cc;
```

#### 2. テーブル／列単位で直接（`MASK` 句等で）適用する方式
* 特定のテーブル・特定の列に対して、マスク用 UDF を直接紐づける（UI の「列マスクを追加」や `ALTER TABLE` / `CREATE TABLE ... MASK` に相当）
* 個別テーブルごとにピンポイントで設定・管理したい場合に向く
* UDF 側で `is_account_group_member(...)` などの条件分岐を書いて制御するケースも多い

```sql
-- テーブル作成時に MASK 句で直接紐づける例
CREATE TABLE bank.safebox.customers (
  id BIGINT,
  email STRING MASK bank.safebox.mask_email
);

-- 既存テーブルの列に後付けする例
ALTER TABLE bank.safebox.customers
ALTER COLUMN email SET MASK bank.safebox.mask_email;
```

#### マスク用 UDF の例（メールアドレスの部分マスク）
* 元の列の型と戻り値の型を合わせる
* 権限のないユーザーには `al****@gmail.com` のように一部を伏せた値を返す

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

### 分散処理におけるパフォーマンスチューニング

####  AQE (Adaptive query execute)
- クエリの実行中に実行計画を修正する機能
- 4つの機能
  - ソート・マージ結合をブロードキャスト・ハッシュ結合にする
    - ソート・マージ結合：両方のテーブルを結合キーでソートしてから突合せる。大規模データ同士の結合で標準
      - ネットワーク越しにワーカー間のデータのやり取り（シャッフル）が発生するので、低速だが全量をメモリに乗せないので安定して処理できる
    - ブロードキャスト・ハッシュ結合：サイズの小さいテーブルを全ての分散ワーカーにコピーしてデータを実行
      - 高速だが小さいデータセットをメモリに乗せる必要があるのでメモリ負荷は高くなる
  - シャッフル交換後にパーティションを動的に合体
  - スキューされたタスクを均等なタスクに再分配
  - 空のリレーションを動的に検知

#### Delta Table のパーティショニング
- Delta Table にも PostgreSQL に似たパーティションを設定可能。
- 指定したカラムの値の分類に沿ってフォルダ分けして格納し、検索時はそれぞれのフォルダを検索する。
  - 上手く使えば必要なファイルだけにアクセスできるため処理が高速化する。
  - 一方で、カラムの値に偏りがあるような場合（Data Skew）、JOIN や GROUP BY などのシャッフル処理が遅くなる可能性がある。
- Databricks では少量データ（1TB未満）のパーティショニングは推奨されていない。
- 新規テーブルには **Liquid Clustering** の利用が推奨されている。

#### データスキューに対する対応
- Repartitioning
  - パーティションを増やしてデータを細分化する
  - これによりクエリ実行時に特定のワーカーにデータが偏ることを防ぐ
- Salting
  - キー自体を分割して別々のワーカーに振り分ける
  - 例えばあるイベントデータにてユーザー`101`にデータが偏っているとき、`A_101`と`B_101`の2キーに分割処理することでワーカーの偏りを防ぐ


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

- option
  - `option("cloudFiles.inferColumnTypes","true")`：スキーマを自動推論して、データ型を設定する（デフォルトでは全てテキスト型として構築される）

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
CREATE OR REFRESH STREAMING TABLE bronze_events (
  CONSTRAINT valid_id EXPECT (id IS NOT NULL) ON VIOLATION DROP ROW -- 制約をつけることも可能
)
AS SELECT *
FROM STREAM read_files('/Volumes/catalog/schema/volume/path', format => 'csv');
```

- 制約の種類
  - `デフォルト`：警告のみを出してそのまま保存
  - `DROP ROW`：違反レコードを破棄してログに記録
  - `FAIL UPDATE`：パイプラインごと失敗

```python
from pyspark import pipelines as dp

@dp.table
@db.expect_or_drop("recent_transaction","transaction_data >= '2025-01-01'")
@db.expect_or_drop("valid_transaction","transaction_id IS NOT NULL")
def silver_sales():
  return spark.readStream("bronze_sales")
```

※`@`はpythonにおけるデコレーター構文。後続で定義されている`silver_sales()`関数に性質を付与している

### 9. SCD Type 2 の構築
- ストリーミング処理の場合：`APPLY CHANGES`
- バッチ処理の場合：`MERGE INTO`

### Null Safe Cast
- `TRY_CASE()`でNull Safeなcastを実現する

### JDBC接続・取り込み（PySpark）
- Python / Java など単体アプリは言語ごとのドライバ・接続方式を使うが、Spark 上は JVM ベースの Spark JDBC 機構に乗るため PySpark からも `spark.read.jdbc(...)` で接続できる

pysparkで外部DBを呼び出しバッチ処理するコード例
```python
jdbc_url = "jdbc:postgresql://db-host:5432/finance"
props = {"user": "<user_name>", "password": "<password>", "driver": "org.postgresql.Driver"}

df = spark.read.jdbc(url=jdbc_url, table="main.accounts", properties=props)
df.write.mode("overwrite").saveAsTable("finance.main.accounts")
```

### Volumeに保存したファイルをクエリする

```sql
SELECT * FROM json
'/Volumes/<catalog_name>/<schema_name>/<volume_name>/<file_path>';
```

### ジョブ内の異なるタスクでパラメータを共有する

ジョブにはパラメータを共有する機能がある。
上流タスクにて
`dbutils.jobs.taskValues.set("変数名", value)`
を宣言することで、ジョブ内で有効な変数を設定できる。

### Auto loader
クラウドストレージに届いたファイルを重複を防ぎながら取り込むための機能。
Pipelineでストリーミングテーブルを構築すると裏で動いている。

#### スキーマの自動推論と進化

`cloudFiles.inferColumnTypes`でスキーマの自動推論が可能。
また`cloudFiles.schemaEvolutionMode`を指定することでスキーマ変更時の挙動を制御できる。
- rescue : スキーマを進化させずストリームを継続しつつ、予期しないカラムなどはレスキューデータとして別の列に保存する
- addNewColumns : スキーマを自動で更新してカラムを追加する
- failOnNewColumns : スキーマの更新を検知するとストリームを失敗させる
- none : スキーマ進化を無効化する。スキーマ更新があると例外が起きてストリームが失敗する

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

### job.ymlの基本構成

```yaml
resources:
  jobs:
    analytics-job:
      name: analytics-job

      # 実行するタスク（順番や依存関係 tasks / depends_on で構成）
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

      # ジョブ実行時のみ作成・破棄されるジョブクラスター定義
      job_clusters:
        - job_cluster_key: default_job_cluster
          new_cluster:
            spark_version: 15.4.x-scala2.12
            node_type_id: i3.xlarge
            num_workers: 2

      # 定期実行スケジュール（必要に応じて設定）
      schedule:
        quartz_cron_expression: "0 0 2 * * ?"
        timezone_id: Asia/Tokyo
        pause_status: UNPAUSED

      # 通知設定（失敗時・成功時など）
      email_notifications:
        on_failure:
          - data-eng-alerts@example.com

      # アクセス権限（ACL）設定
      permissions:
        - group_name: devops-team
          level: CAN_MANAGE
        - group_name: qa-team
          level: CAN_VIEW
```

### DABs コマンド
※実態は Databricks CLI のサブコマンド群
- `databricks bundle deploy`: 指定のワークスペースにデプロイ
- `databricks bundle run`: 指定のワークスペースにデプロイされているジョブを起動
- `databricks bundle validate`: 静的構文チェック
- `databricks bundle test`: ワークスペースでテストを実行
  - `test` はワークスペースで実行されるため、事前に `deploy` が必要。
  - そのため、静的構文チェック → ローカルでの `pytest` などの実行フローが推奨される（CI/CDに必須ではない）。
- `databricks bundle deploye -t prod --fail-on-active-runs`
  - デプロイ対象がジョブ実行中の場合デプロイを失敗させるコマンド
  - 実行中のデプロイ（ホットデプロイ）はできないので、実行タイミングと衝突しないようにする必要がある。
