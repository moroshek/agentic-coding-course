"""
Example application demonstrating structured logging.

Uses hybrid dotted namespace pattern for AI-optimized observability.
"""

from app.core.logging import get_logger, set_request_id, setup_logging


def simulate_user_registration(email: str) -> dict[str, str]:
    """
    Simulate user registration process with structured logging.

    Args:
        email: User email address

    Returns:
        User data dictionary

    Example:
        >>> user = simulate_user_registration("user@example.com")
        >>> user["email"]
        'user@example.com'
    """
    logger = get_logger(__name__)

    # Log registration start
    logger.info(
        "user.registration_started",
        email=email,
        source="api",
    )

    # Simulate validation
    if "@" not in email:
        logger.warning(
            "user.registration_rejected",
            email=email,
            reason="invalid_email_format",
        )
        raise ValueError("Invalid email format")

    logger.info(
        "user.registration_validated",
        email=email,
    )

    # Simulate user creation
    user_id = "12345"
    user_data = {
        "id": user_id,
        "email": email,
        "status": "active",
    }

    # Log successful completion
    logger.info(
        "user.registration_completed",
        user_id=user_id,
        email=email,
    )

    return user_data


def simulate_database_operation() -> bool:
    """
    Simulate database connection and query with structured logging.

    Returns:
        True if operation successful

    Example:
        >>> result = simulate_database_operation()
        >>> result
        True
    """
    logger = get_logger(__name__)

    # Log connection initialization
    logger.info(
        "database.connection_initialized",
        host="localhost",
        port=5432,
        database="app_db",
    )

    # Simulate query
    logger.info(
        "database.query_started",
        query="SELECT * FROM users",
        params={},
    )

    try:
        # Simulate successful query
        result_count = 10
        logger.info(
            "database.query_completed",
            query="SELECT * FROM users",
            result_count=result_count,
            duration_ms=45.2,
        )
        return True
    except Exception as exc:
        # Log failure with exception info
        logger.error(
            "database.query_failed",
            query="SELECT * FROM users",
            exc_info=exc,
        )
        return False


def simulate_api_request(endpoint: str) -> dict[str, str]:
    """
    Simulate API request handling with request ID correlation.

    Args:
        endpoint: API endpoint path

    Returns:
        Response dictionary

    Example:
        >>> response = simulate_api_request("/api/users")
        >>> "request_id" in response
        True
    """
    logger = get_logger(__name__)

    # Set request ID for correlation
    request_id = set_request_id()

    # Log request start
    logger.info(
        "request.started",
        method="GET",
        path=endpoint,
        client_ip="192.168.1.100",
    )

    # Simulate request processing
    logger.info(
        "request.processing",
        endpoint=endpoint,
    )

    # Log request completion
    logger.info(
        "request.completed",
        method="GET",
        path=endpoint,
        status_code=200,
        duration_ms=123.4,
    )

    return {
        "request_id": request_id,
        "status": "success",
        "data": "Sample response",
    }


def main() -> None:
    """
    Main entry point demonstrating structured logging patterns.

    Demonstrates:
        - Hybrid dotted namespace pattern
        - Request ID correlation
        - Exception handling with exc_info
        - Multiple domain components (user, database, request)
    """
    # Initialize logging
    setup_logging(log_level="INFO")
    logger = get_logger(__name__)

    logger.info(
        "application.startup",
        environment="development",
        version="0.1.0",
    )

    print("\n=== Structured Logging Examples ===\n")

    # Example 1: User registration flow
    print("1. User Registration Flow:")
    try:
        user = simulate_user_registration("alice@example.com")
        print(f"   ✓ User registered: {user['email']}")
    except ValueError as e:
        print(f"   ✗ Registration failed: {e}")

    print()

    # Example 2: Invalid email
    print("2. Invalid Email Handling:")
    try:
        _ = simulate_user_registration("invalid-email")
    except ValueError:
        print("   ✓ Invalid email rejected as expected")

    print()

    # Example 3: Database operations
    print("3. Database Operations:")
    success = simulate_database_operation()
    status = "succeeded" if success else "failed"
    icon = "✓" if success else "✗"
    print(f"   {icon} Database operation {status}")

    print()

    # Example 4: API request with correlation
    print("4. API Request with Request ID:")
    response = simulate_api_request("/api/users")
    print(f"   ✓ Request completed: {response['request_id']}")

    print()

    logger.info(
        "application.shutdown",
    )

    print("\n=== Check logs above for JSON output ===")
    print("All logs include:")
    print("  - event: hybrid dotted namespace (domain.component.action_state)")
    print("  - timestamp: ISO format")
    print("  - request_id: correlation across operations")
    print("  - level: log level")
    print("  - Additional context: email, user_id, duration, etc.")


if __name__ == "__main__":
    main()
