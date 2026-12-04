"""Lightweight verification: run `python -m unittest discover -s tests -v`.

Tests assert data shape, labels, independent splits and published benchmark results.
"""
import json
import unittest
from pathlib import Path
import numpy as np
import pandas as pd
from src.fcg_analysis import ROOT,run_all

class TestReproducibility(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.metrics=run_all()

    def test_data_provenance_shape(self):
        p=ROOT/'data'/'raw'
        self.assertEqual(pd.read_csv(p/'virkler_digitized_80_points.csv').shape[0],80)
        self.assertEqual(pd.read_csv(p/'amjad_2017_14_specimens.csv').specimen_id.nunique(),14)
        self.assertEqual(pd.read_csv(p/'zangeneh_2022_table2_six_rate_rows.csv').shape[0],6)

    def test_specimen_level_separation(self):
        v=self.metrics['virkler_phase_II']
        self.assertEqual(len(v['train_specimens']),6)
        self.assertEqual(len(v['test_specimens']),2)
        self.assertTrue(set(v['train_specimens']).isdisjoint(set(v['test_specimens'])))
        self.assertEqual(v['n_derived'],64)

    def test_virkler_reproduced_metrics(self):
        v=self.metrics['virkler_phase_II']
        self.assertAlmostEqual(v['r2'],0.9876662071392357,places=8)
        self.assertAlmostEqual(v['m'],2.835177552416855,places=6)

    def test_amjad_propagation_interval_is_not_rate(self):
        a=self.metrics['amjad_phase_III_intervals']
        self.assertIn('NOT da/dN',a['strict_overload_holdout']['target'])
        self.assertEqual(a['strict_overload_holdout']['test_ids'],['C10','C11'])
        self.assertAlmostEqual(a['treatment_plus_overload']['mae'],22004.85448602666,places=4)
        self.assertLess(a['treatment_plus_overload']['mae'],a['treatment_only']['mae'])

    def test_zangeneh_real_rates_and_heldout_groups(self):
        z=self.metrics['zangeneh_phase_III_direct_rates']
        self.assertEqual(z['rs_interaction']['n_heldout_deltaK_folds'],3)
        self.assertLess(z['rs_interaction']['mae'],z['paris_only']['mae'])
        self.assertGreater(z['rs_interaction']['rmse'],z['paris_only']['rmse'])
        self.assertEqual(z['rs_interaction']['n_group_condition_rows'],6)

if __name__=='__main__':unittest.main()
