"""Unit tests for the Flask application.

This test module verifies that the Flask application is correctly created
and the SQLAlchemy database engine is properly configured.
"""

import unittest

from core import createapp, database


class TestAppCreation(unittest.TestCase):
    """Test case for verifying Flask application creation and DB configuration."""

    def setUp(self):
        """
        Set up the test environment.

        Creates an app instance using the development configuration
        and pushes the app context.
        """
        self.app = createapp("config.DevelopmenConfig")
        self.app_context = self.app.app_context()
        self.app_context.push()

    def test_database_connection(self):
        """
        Test database engine initialization.

        Ensures that the SQLAlchemy engine is not None after app creation.
        """
        with self.app.app_context():
            self.assertIsNotNone(database.engine)

    def tearDown(self):
        """
        Tear down the test environment.

        Pops the app context after the test.
        """
        self.app_context.pop()


if __name__ == "__main__":
    unittest.main()
