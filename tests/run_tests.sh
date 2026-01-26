#!/bin/bash
# Run all Airflow tests with different test suites

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}╔══════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║   Airflow MLOps Test Suite Runner       ║${NC}"
echo -e "${BLUE}╚══════════════════════════════════════════╝${NC}"
echo ""

# Function to run tests
run_tests() {
    local test_type=$1
    local test_path=$2
    local marker=$3
    
    echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${BLUE}Running ${test_type}...${NC}"
    echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    
    if [ -n "$marker" ]; then
        pytest $test_path -m "$marker" -v
    else
        pytest $test_path -v
    fi
    
    if [ $? -eq 0 ]; then
        echo -e "${GREEN}✅ ${test_type} PASSED${NC}"
    else
        echo -e "${RED}❌ ${test_type} FAILED${NC}"
        return 1
    fi
    echo ""
}

# Change to tests directory
cd "$(dirname "$0")"

# Check if pytest is installed
if ! command -v pytest &> /dev/null; then
    echo -e "${RED}Error: pytest is not installed${NC}"
    echo "Install with: pip install -r requirements-test.txt"
    exit 1
fi

# Parse command line arguments
TEST_SUITE=${1:-"all"}

case $TEST_SUITE in
    "static")
        echo -e "${BLUE}Running Static Tests Only${NC}"
        run_tests "Static Tests" "static/" "static"
        ;;
    
    "runtime")
        echo -e "${BLUE}Running Runtime Tests Only${NC}"
        run_tests "Runtime Tests" "runtime/" "runtime"
        ;;
    
    "infrastructure"|"infra")
        echo -e "${BLUE}Running Infrastructure Tests Only${NC}"
        echo -e "${YELLOW}⚠️  Warning: Infrastructure tests may stop/restart services${NC}"
        read -p "Continue? (y/n) " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            run_tests "Infrastructure Tests" "infrastructure/" "infrastructure"
        fi
        ;;
    
    "data"|"data_quality")
        echo -e "${BLUE}Running Data Quality Tests Only${NC}"
        run_tests "Data Quality Tests" "data_quality/" "data_quality"
        ;;
    
    "quick"|"fast")
        echo -e "${BLUE}Running Quick Tests (excluding slow and chaos tests)${NC}"
        run_tests "Quick Tests" "." "-m 'not slow and not chaos'"
        ;;
    
    "all")
        echo -e "${BLUE}Running All Test Suites (excluding chaos tests)${NC}"
        echo ""
        
        run_tests "1️⃣ Static Tests" "static/" "static" || exit 1
        run_tests "2️⃣ Runtime Tests" "runtime/" "runtime" || exit 1
        run_tests "3️⃣ Data Quality Tests" "data_quality/" "data_quality" || exit 1
        
        echo -e "${YELLOW}Skipping Infrastructure/Chaos tests by default${NC}"
        echo -e "${YELLOW}Run with './run_tests.sh infra' to include them${NC}"
        
        echo ""
        echo -e "${GREEN}╔══════════════════════════════════════════╗${NC}"
        echo -e "${GREEN}║  All test suites completed successfully  ║${NC}"
        echo -e "${GREEN}╚══════════════════════════════════════════╝${NC}"
        ;;
    
    "chaos")
        echo -e "${RED}Running Chaos/Destructive Tests${NC}"
        echo -e "${YELLOW}⚠️  WARNING: These tests will stop and restart services!${NC}"
        echo -e "${YELLOW}⚠️  Only run in test environment!${NC}"
        read -p "Are you sure? (y/n) " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            run_tests "Chaos Tests" "infrastructure/" "chaos"
        fi
        ;;
    
    "coverage")
        echo -e "${BLUE}Running All Tests with Coverage${NC}"
        pytest . --cov=../dags --cov-report=html --cov-report=term-missing \
               -m "not chaos" -v
        echo -e "${GREEN}Coverage report generated in htmlcov/index.html${NC}"
        ;;
    
    "help"|"-h"|"--help")
        echo "Usage: ./run_tests.sh [TEST_SUITE]"
        echo ""
        echo "Test Suites:"
        echo "  static          - Static analysis (DAG validation, linting)"
        echo "  runtime         - Runtime behavior (failures, retries, SLA)"
        echo "  infrastructure  - Infrastructure resilience tests"
        echo "  data_quality    - Data validation and quality tests"
        echo "  quick           - Quick tests (excludes slow tests)"
        echo "  all             - All tests except chaos tests (default)"
        echo "  chaos           - Destructive/chaos tests only"
        echo "  coverage        - Run tests with coverage report"
        echo "  help            - Show this help message"
        echo ""
        echo "Examples:"
        echo "  ./run_tests.sh               # Run all safe tests"
        echo "  ./run_tests.sh static        # Run only static tests"
        echo "  ./run_tests.sh quick         # Run fast tests only"
        echo "  ./run_tests.sh coverage      # Run with coverage"
        ;;
    
    *)
        echo -e "${RED}Unknown test suite: $TEST_SUITE${NC}"
        echo "Run './run_tests.sh help' for available options"
        exit 1
        ;;
esac
