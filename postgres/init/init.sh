#!/bin/bash
set -e

# シェルスクリプト経由なので、環境変数 ($APP_USER など) がそのまま使えます！
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<-EOSQL
    -- 1. アプリ専用ユーザーの作成
    CREATE USER "$APP_USER" WITH PASSWORD '$APP_PASSWORD';

    -- 2. 権限の付与
    GRANT CONNECT ON DATABASE "$DB_NAME" TO "$APP_USER";

    -- 3. データベースを切り替えて初期権限を設定
    \c "$DB_NAME"

    ALTER DEFAULT PRIVILEGES IN SCHEMA public 
    GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO "$APP_USER";

    ALTER DEFAULT PRIVILEGES IN SCHEMA public 
    GRANT USAGE, SELECT ON SEQUENCES TO "$APP_USER";
EOSQL
