"""Generic single-database configuration."""

from alembic import config as alembic_config
import os

# Configuration object
this_file_dir = os.path.dirname(os.path.realpath(__file__))


class Config(alembic_config.Config):
    """Alembic configuration."""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Set sqlalchemy.url from environment
        self.set_main_option(
            'sqlalchemy.url',
            os.getenv('DATABASE_URL', 'sqlite:///./test.db')
        )


# Create config
config = Config(os.path.join(this_file_dir, 'alembic.ini'))
