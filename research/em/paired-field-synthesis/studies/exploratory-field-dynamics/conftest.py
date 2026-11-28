"""Experiment recording, not a model. Assertions concern numerical integrity only."""
import csv
import os
from pathlib import Path
import numpy as np
import pytest


@pytest.fixture
def record(request):
    """Save a rectangular numerical observation table when explicitly requested."""
    def save(rows):
        assert rows, 'Experiment did not return observations'
        keys = list(rows[0])
        for row in rows:
            assert list(row) == keys, 'Inconsistent measurement schema'
            for value in row.values():
                if isinstance(value, (float, int, np.number)):
                    assert np.isfinite(value), f'Non-finite observation: {row}'
        output = os.getenv('GFD_EXPLORATION_OUTPUT')
        if output:
            folder = Path(output)
            folder.mkdir(parents=True, exist_ok=True)
            with (folder / (request.node.name.split('_')[1] + '.csv')).open('w', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=keys)
                writer.writeheader()
                writer.writerows(rows)
    return save


@pytest.fixture(scope='session')
def native():
    """Standalone copy of the inherited parent fixture for this volume."""
    from native_h36 import native as build_native
    return build_native()
