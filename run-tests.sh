#!/bin/bash
set -euo pipefail

export ENVIRONMENT="test"

echo "🔥 Spinning up test DB..."
if sudo docker compose -f docker-compose.test.yml up -d; then
    echo "✅ Test DB started successfully."
else
    echo "❌ Failed to start test DB. Aborting tests."
    exit 1
fi

# Wait for DB to be ready
echo "⏳ Waiting for database to be ready..."
for i in {1..20}; do
    if pg_isready -h localhost -p 45270 -U automate_test_user >/dev/null 2>&1; then
        echo "✅ Database is ready!"
        break
    fi
    sleep 0.5
done

# Optional: error if DB never became ready
if ! pg_isready -h localhost -p 45270 -U automate_test_user >/dev/null 2>&1; then
    echo "❌ Database never became ready."
    sudo docker compose -f docker-compose.test.yml down
    exit 1
fi

echo "🧪 Running tests..."
python3 -m pytest tests/ || {
    echo "❌ Tests failed."
    sudo docker compose -f docker-compose.test.yml down
    exit 1
}

echo "✅ Tests passed!"

echo "🧹 Tearing down test environment..."
sudo docker compose -f docker-compose.test.yml down
