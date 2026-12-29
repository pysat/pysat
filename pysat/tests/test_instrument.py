#!/usr/bin/env python
# Full license can be found in License.md
# Full author list can be found in .zenodo.json file
# DOI:10.5281/zenodo.1199703
#
# Review Status for Classified or Controlled Information by NRL
# -------------------------------------------------------------
# DISTRIBUTION STATEMENT A: Approved for public release. Distribution is
# unlimited.
# ----------------------------------------------------------------------------
# -*- coding: utf-8 -*-
"""Tests the pysat Instrument object and methods."""

import datetime as dt
from importlib import reload
import numpy as np
import pandas as pds
import pytest
import warnings
import xarray as xr

import pysat
import pysat.instruments.pysat_ndtesting
import pysat.instruments.pysat_testing

from pysat.tests.classes.cls_instrument_access import InstAccessTests
from pysat.tests.classes.cls_instrument_integration import InstIntegrationTests
from pysat.tests.classes.cls_instrument_iteration import InstIterationTests
from pysat.tests.classes.cls_instrument_property import InstPropertyTests
from pysat.utils import testing


class TestBasics(InstAccessTests, InstIntegrationTests, InstIterationTests,
                 InstPropertyTests):
    """Unit tests for pysat.Instrument object."""

    def setup_class(self):
        """Set up class-level variables once before all methods."""

        self.xarray_epoch_name = 'time'
        self.testing_kwargs = {'test_init_kwarg': True,
                               'test_clean_kwarg': False,
                               'test_preprocess_kwarg': 'test_phrase',
                               'test_load_kwarg': 'bright_light',
                               'test_list_files_kwarg': 'sleep_tight',
                               'test_list_remote_kwarg': 'one_eye_open',
                               'test_download_kwarg': 'exit_night'}
        return

    def teardown_class(self):
        """Clean up class-level variables once after all methods."""

        del self.testing_kwargs, self.xarray_epoch_name
        return

    def setup_method(self):
        """Set up the unit test environment for each method."""

        reload(pysat.instruments.pysat_testing)
        self.testInst = pysat.Instrument(platform='pysat', name='testing',
                                         num_samples=10, clean_level='clean',
                                         update_files=True,
                                         **self.testing_kwargs)
        self.ref_time = pysat.instruments.pysat_testing._test_dates['']['']
        self.ref_doy = int(self.ref_time.strftime('%j'))
        self.out = None
        return

    def teardown_method(self):
        """Clean up the unit test environment after each method."""

        del self.testInst, self.out, self.ref_time, self.ref_doy
        return

    def check_nonstandard_cadence(self):
        """Check for nonstandard cadence in tests."""

        if hasattr(self, 'freq'):
            min_freq = pds.tseries.frequencies.to_offset('D')
            return pds.tseries.frequencies.to_offset(self.freq) != min_freq
        else:
            # Uses standard frequency
            return False


class TestInstCadence(TestBasics):
    """Unit tests for pysat.Instrument objects with the default file cadance."""

    def setup_method(self):
        """Set up the unit test environment for each method."""

        reload(pysat.instruments.pysat_testing)
        self.ref_time = pysat.instruments.pysat_testing._test_dates['']['']
        self.freq = 'D'

        date_range = pds.date_range(self.ref_time - pds.DateOffset(years=1),
                                    self.ref_time + pds.DateOffset(years=2)
                                    - pds.DateOffset(days=1), freq=self.freq)
        self.testInst = pysat.Instrument(platform='pysat', name='testing',
                                         num_samples=10, clean_level='clean',
                                         update_files=True,
                                         file_date_range=date_range,
                                         **self.testing_kwargs)
        self.ref_doy = int(self.ref_time.strftime('%j'))
        self.out = None
        return

    def teardown_method(self):
        """Clean up the unit test environment after each method."""

        del self.testInst, self.out, self.ref_time, self.ref_doy, self.freq
        return


class TestInstMonthlyCadence(TestInstCadence):
    """Unit tests for pysat.Instrument objects with a monthly file cadance."""

    def setup_method(self):
        """Set up the unit test environment for each method."""

        reload(pysat.instruments.pysat_testing)
        self.ref_time = pysat.instruments.pysat_testing._test_dates['']['']
        self.freq = 'MS'

        date_range = pds.date_range(self.ref_time - pds.DateOffset(years=1),
                                    self.ref_time
                                    + pds.DateOffset(years=2, days=-1),
                                    freq=self.freq)
        self.testInst = pysat.Instrument(platform='pysat', name='testing',
                                         num_samples=10, clean_level='clean',
                                         update_files=True,
                                         file_date_range=date_range,
                                         **self.testing_kwargs)
        self.ref_doy = int(self.ref_time.strftime('%j'))
        self.out = None
        return

    def teardown_method(self):
        """Clean up the unit test environment after each method."""

        del self.testInst, self.out, self.ref_time, self.ref_doy, self.freq
        return


class TestInstYearlyCadence(TestInstCadence):
    """Unit tests for pysat.Instrument objects with a monthly file cadance."""

    def setup_method(self):
        """Set up the unit test environment for each method."""

        reload(pysat.instruments.pysat_testing)
        self.ref_time = pysat.instruments.pysat_testing._test_dates['']['']
        self.freq = 'YS'

        # Since these are yearly files, use a longer date range
        date_range = pds.date_range(self.ref_time - pds.DateOffset(years=1),
                                    self.ref_time
                                    + pds.DateOffset(years=5, days=-1),
                                    freq=self.freq)
        self.testInst = pysat.Instrument(platform='pysat', name='testing',
                                         num_samples=10, clean_level='clean',
                                         update_files=True,
                                         file_date_range=date_range,
                                         **self.testing_kwargs)
        self.ref_doy = int(self.ref_time.strftime('%j'))
        self.out = None
        return

    def teardown_method(self):
        """Clean up the unit test environment after each method."""

        del self.testInst, self.out, self.ref_time, self.ref_doy, self.freq
        return


class TestBasicsInstModule(TestBasics):
    """Basic tests for instrument instantiated via inst_module."""

    def setup_method(self):
        """Set up the unit test environment for each method."""

        reload(pysat.instruments.pysat_testing)
        imod = pysat.instruments.pysat_testing
        self.testInst = pysat.Instrument(inst_module=imod, num_samples=10,
                                         clean_level='clean', update_files=True,
                                         **self.testing_kwargs)
        self.ref_time = imod._test_dates['']['']
        self.ref_doy = int(self.ref_time.strftime('%j'))
        self.out = None
        return

    def teardown_method(self):
        """Clean up the unit test environment after each method."""

        del self.testInst, self.out, self.ref_time, self.ref_doy
        return


class TestBasicsNDXarray(TestBasics):
    """Basic tests for ND xarray `pysat.Instrument`.

    Note
    ----
    Includes additional tests for multidimensional objects.

    """

    def setup_method(self):
        """Set up the unit test environment for each method."""

        reload(pysat.instruments.pysat_ndtesting)
        self.testInst = pysat.Instrument(platform='pysat', name='ndtesting',
                                         num_samples=10, clean_level='clean',
                                         update_files=True,
                                         **self.testing_kwargs)
        self.ref_time = pysat.instruments.pysat_ndtesting._test_dates['']['']
        self.ref_doy = int(self.ref_time.strftime('%j'))
        self.out = None
        return

    def teardown_method(self):
        """Clean up the unit test environment after each method."""

        del self.testInst, self.out, self.ref_time, self.ref_doy
        return

    def test_setting_data_as_tuple(self):
        """Test setting data as a tuple."""

        self.testInst.load(self.ref_time.year, self.ref_doy)
        self.testInst['doubleMLT'] = ('time', 2. * self.testInst['mlt'].values)
        assert np.all(self.testInst['doubleMLT'] == 2. * self.testInst['mlt'])
        return

    def test_xarray_not_empty_notime(self):
        """Test that xarray empty is False even if there is no time data."""
        # Load data and confirm it exists
        self.testInst.load(date=self.ref_time)
        assert not self.testInst.empty

        # Downselect to no time data
        self.testInst.data = self.testInst[self.ref_time + dt.timedelta(days=1):
                                           self.ref_time + dt.timedelta(days=2)]
        assert not self.testInst.empty
        assert len(self.testInst.index) == 0
        for dim in self.testInst.data.dims:
            if dim != 'time':
                assert len(self.testInst[dim]) > 0
        return

    @pytest.mark.parametrize("index", [(0),
                                       ([0, 1, 2, 3]),
                                       (slice(0, 10)),
                                       (np.array([0, 1, 2, 3]))])
    def test_data_access_by_2d_indices_and_name(self, index):
        """Check that variables and be accessed by each supported index type.

        Parameters
        ----------
        index : iterable
            Indexing iterable to test, such as lists, arrays, slices

        """

        self.testInst.load(self.ref_time.year, self.ref_doy)
        assert np.all(self.testInst[index, index, 'profiles']
                      == self.testInst.data['profiles'][index, index])
        return

    def test_data_access_by_2d_tuple_indices_and_name(self):
        """Check that variables and be accessed by multi-dim tuple index."""

        self.testInst.load(date=self.ref_time)
        index = ([0, 1, 2, 3], [0, 1, 2, 3])
        assert np.all(self.testInst[index, 'profiles']
                      == self.testInst.data['profiles'][index[0], index[1]])
        return

    def test_data_access_bad_dimension_tuple(self):
        """Test raises ValueError for mismatched tuple index and data dims."""

        self.testInst.load(date=self.ref_time)
        index = ([0, 1, 2, 3], [0, 1, 2, 3], [0, 1, 2, 3])

        with pytest.raises(ValueError) as verr:
            self.testInst[index, 'profiles']

        estr = 'not convert tuple'
        assert str(verr).find(estr) > 0
        return

    def test_data_access_bad_dimension_for_multidim(self):
        """Test raises ValueError for mismatched index and data dimensions."""

        self.testInst.load(date=self.ref_time)
        index = [0, 1, 2, 3]

        with pytest.raises(ValueError) as verr:
            self.testInst[index, index, index, 'profiles']

        estr = "don't match data"
        assert str(verr).find(estr) > 0
        return

    @pytest.mark.parametrize("changed,fixed",
                             [(0, slice(1, None)),
                              ([0, 1, 2, 3], slice(4, None)),
                              (slice(0, 10), slice(10, None)),
                              (np.array([0, 1, 2, 3]), slice(4, None))])
    def test_setting_partial_data_by_2d_indices_and_name(self, changed, fixed):
        """Check that data can be set using each supported index type.

        Parameters
        ----------
        changed : int, list, slice, or np.array
            Index locations to change within test
        fixed : slice
            Index slice for locations unaffected

        """

        self.testInst.load(self.ref_time.year, self.ref_doy)
        self.testInst['doubleProfile'] = 2. * self.testInst['profiles']
        self.testInst[changed, changed, 'doubleProfile'] = 0
        assert np.all(np.all(self.testInst[fixed, fixed, 'doubleProfile']
                             == 2. * self.testInst[fixed, 'profiles']))
        assert np.all(np.all(self.testInst[changed, changed, 'doubleProfile']
                             == 0))
        return

    @pytest.mark.parametrize("data,target",
                             [(xr.Dataset(), True),
                              (xr.Dataset({'time': []}), True),
                              (xr.Dataset({'lat': [], 'lon': []}), True),
                              (xr.Dataset({'time': [], 'lon': [0.]}), False),
                              (xr.Dataset({'lat': [0.], 'lon': [0.]}), False)])
    def test_xarray_empty_conditions(self, data, target):
        """Test that multiple xarray empty conditions are satisfied.

        Parameters
        ----------
        data : xr.Dataset
            Sample data object to check for emptiness.
        target : bool
            Target response for `self.testInst.empty`.

        """

        self.testInst.data = data
        assert self.testInst.empty == target
        return

    @pytest.mark.parametrize("val,warn_msg",
                             [([], "broadcast as NaN"),
                              (27., "Broadcast over epoch"),
                              (np.array([27.]), "Broadcast over epoch")])
    def test_set_xarray_single_value_warnings(self, val, warn_msg):
        """Check for warning messages when setting xarray values.

        Parameters
        ----------
        val : float or iterable
            Value to be added as a new data variable.
        warn_msg : str
            Excerpt from expected warning message.

        """

        warnings.simplefilter("always")

        self.testInst.load(date=self.ref_time)

        with warnings.catch_warnings(record=True) as self.war:
            self.testInst["new_val"] = val
        testing.eval_warnings(self.war, warn_msg, warn_type=UserWarning)

    def test_set_xarray_single_value_errors(self):
        """Check for warning messages when setting xarray values.

        Parameters
        ----------
        val : float or iterable
            Value to be added as a new data variable.
        warn_msg : str
            Excerpt from expected warning message.

        """

        self.testInst.load(date=self.ref_time)
        self.testInst.data = self.testInst.data.assign_coords(
            {'preset_val': np.array([1.0, 2.0])})

        with pytest.raises(ValueError) as verr:
            self.testInst['preset_val'] = 1.0

        estr = 'Shape of input does not match'
        assert str(verr).find(estr) > 0
        return

    @pytest.mark.parametrize("new_val", [3.0, np.array([3.0])])
    def test_set_xarray_single_value_broadcast(self, new_val):
        """Check that single values are correctly broadcast.

        Parameters
        ----------
        new_val : float or iterable
            Should be a single value, potentially an array with one element.

        """

        self.testInst.load(date=self.ref_time)
        self.testInst.data = self.testInst.data.assign_coords(
            {'preset_val': 1.0})

        self.testInst['preset_val'] = new_val
        self.testInst['new_val'] = new_val
        # Existing coords should be not be broadcast
        assert self.testInst['preset_val'].size == 1
        # New variables broadcast over time
        assert len(self.testInst['new_val']) == len(self.testInst.index)
        return

    @pytest.mark.parametrize("mask_type", ["DataArray", "ndarray", "list"])
    @pytest.mark.parametrize("var_name", ["profiles", "images"])
    def test_nd_boolean_mask_get_and_set(self, mask_type, var_name):
        """Test 2-D and 3-D boolean mask access and assignment on xarray.

        Parameters
        ----------
        mask_type : str
            Container type for the mask ('DataArray', 'ndarray', or 'list').
        var_name : str
            Multidimensional variable to mask ('profiles' or 'images').

        """

        self.testInst.load(date=self.ref_time)
        da = self.testInst.data[var_name]
        da.attrs['test_attr'] = 'keep_me'

        # Create a non-rectangular mask scattered across all dimensions
        raw_mask = np.zeros(da.shape, dtype=bool)
        raw_mask.flat[::7] = True
        if mask_type == "DataArray":
            mask = xr.DataArray(raw_mask, dims=da.dims, coords=da.coords)
        elif mask_type == "ndarray":
            mask = raw_mask
        else:
            mask = raw_mask.tolist()

        # Access via N-D boolean mask returns 1-D DataArray with coordinates
        selected = self.testInst[mask, var_name]
        assert isinstance(selected, xr.DataArray), (
            "Expected xr.DataArray from multidimensional boolean mask")
        assert selected.dims == ('points',), (
            "Expected 'points' dimension on masked multidimensional result")
        assert np.array_equal(selected.values, da.values[raw_mask]), (
            "Masked multidimensional values do not match NumPy reference")
        for dim in da.dims:
            assert dim in selected.coords, (
                "Coordinate {:} missing from masked result".format(dim))

        # Round-trip assignment with subset array
        orig = da.values.copy()
        repl = selected * 2.0 + 1.0
        self.testInst[mask, var_name] = repl
        assert np.allclose(self.testInst[mask, var_name].values, repl.values), (
            "Subset-array masked assignment failed")
        assert np.array_equal(self.testInst.data[var_name].values[~raw_mask],
                              orig[~raw_mask]), (
            "Unmasked values changed during subset-array assignment")

        # Scalar assignment preserves attrs and coordinates
        self.testInst[mask, var_name] = -42.0
        assert np.all(self.testInst[mask, var_name].values == -42.0), (
            "Scalar masked assignment failed")
        assert self.testInst.data[var_name].attrs.get('test_attr') == 'keep_me'

        # Full-shape array assignment replaces only masked positions
        full_vals = np.full(da.shape, 77.0)
        self.testInst[mask, var_name] = full_vals
        assert np.all(self.testInst[mask, var_name].values == 77.0), (
            "Full-shape masked assignment failed")
        assert np.array_equal(self.testInst.data[var_name].values[~raw_mask],
                              orig[~raw_mask]), (
            "Unmasked values changed during full-shape assignment")

        # All-False N-D mask returns empty DataArray and leaves data untouched
        empty_mask = np.zeros(da.shape, dtype=bool)
        empty_sel = self.testInst[empty_mask, var_name]
        assert empty_sel.size == 0 and empty_sel.dims == ('points',), (
            "All-False N-D mask should return empty DataArray")
        before_noop = self.testInst.data[var_name].values.copy()
        self.testInst[empty_mask, var_name] = -999.0
        assert np.array_equal(self.testInst.data[var_name].values,
                              before_noop), (
            "All-False N-D mask assignment modified data")
        return

    def test_nd_boolean_mask_transposed_and_partial_dims(self):
        """Test transposed and partial-dimension xarray boolean masks."""

        self.testInst.load(date=self.ref_time)

        # Transposed 2-D DataArray mask on profiles ('time', 'profile_height')
        da_prof = self.testInst.data['profiles']
        raw_2d = np.zeros(da_prof.shape, dtype=bool)
        raw_2d[0, 1] = True
        raw_2d[3, 4] = True
        raw_2d[8, 2] = True
        mask_t = xr.DataArray(raw_2d, dims=da_prof.dims,
                              coords=da_prof.coords).T
        sel_t = self.testInst[mask_t, 'profiles']
        assert np.array_equal(sel_t.values, da_prof.values[raw_2d]), (
            "Transposed DataArray mask returned wrong values")
        self.testInst[mask_t, 'profiles'] = -7.0
        assert np.all(self.testInst.data['profiles'].values[raw_2d] == -7.0)
        assert np.all(self.testInst.data['profiles'].values[~raw_2d] != -7.0)

        # Partial leading 2-D mask ('time', 'x') on 3-D 'images'
        da_img = self.testInst.data['images']
        m_tx = np.zeros((da_img.sizes['time'], da_img.sizes['x']), dtype=bool)
        m_tx[1, 2] = True
        m_tx[6, 5] = True
        sel_tx = self.testInst[m_tx, 'images']
        assert sel_tx.dims == ('points', 'y') and sel_tx.shape == (2, 7)
        assert np.array_equal(sel_tx.values, da_img.values[m_tx])
        self.testInst[m_tx, 'images'] = -11.0
        assert np.all(self.testInst.data['images'].values[m_tx] == -11.0)

        # Partial trailing 2-D DataArray mask ('x', 'y') on 3-D 'images'
        m_xy = np.zeros((da_img.sizes['x'], da_img.sizes['y']), dtype=bool)
        m_xy[0, 1] = True
        m_xy[4, 3] = True
        m_xy_da = xr.DataArray(m_xy, dims=('x', 'y'),
                               coords={'x': da_img.coords['x'],
                                       'y': da_img.coords['y']})
        sel_xy = self.testInst[m_xy_da, 'images']
        assert sel_xy.dims == ('time', 'points') and sel_xy.shape == (10, 2)
        new_xy = np.full((10, 2), -22.0)
        self.testInst[m_xy_da, 'images'] = new_xy
        assert np.all(self.testInst.data['images'].values[:, m_xy] == -22.0)
        return

    def test_boolean_mask_non_epoch_coord_and_per_dim(self):
        """Test non-epoch 1-D coordinate and per-dimension boolean masks."""

        self.testInst.load(date=self.ref_time)

        # 1-D non-epoch coordinate mask ('z')
        mask_z = self.testInst['z'] > 2
        assert np.array_equal(self.testInst[mask_z, 'z'].values,
                              np.array([3, 4]))
        assert np.array_equal(self.testInst[mask_z.values, 'z'].values,
                              np.array([3, 4]))
        # 1-D DataArray mask along non-epoch dim of 2-D variable
        sub_vp = self.testInst[mask_z, 'variable_profiles']
        assert sub_vp.shape == (len(self.testInst.index), 2)
        self.testInst[mask_z, 'variable_profiles'] = -3.0
        assert np.all(self.testInst[mask_z, 'variable_profiles'].values == -3.0)
        self.testInst[mask_z, 'z'] = -1
        assert np.array_equal(self.testInst['z'].values,
                              np.array([0, 1, 2, -1, -1]))

        # Per-dimension mixed masks and tuple-of-masks on 'profiles'
        mt = self.testInst['mlt'] > self.testInst['mlt'].mean()
        mh = self.testInst['profile_height'] >= 2
        expected = self.testInst.data['profiles'].values[
            np.ix_(mt.values, mh.values)]
        assert np.array_equal(self.testInst[mt, mh, 'profiles'].values,
                              expected)
        assert np.array_equal(self.testInst[(mt, mh), 'profiles'].values,
                              expected)
        self.testInst[mt, mh, 'profiles'] = -8.0
        assert np.all(self.testInst[mt, mh, 'profiles'].values == -8.0)
        self.testInst[(mt, mh), 'profiles'] = -9.0
        assert np.all(self.testInst[mt, mh, 'profiles'].values == -9.0)
        return

    def test_boolean_mask_dtype_promotion_and_extra_time_coords(self):
        """Test dtype promotion, scalar DataArray, points dim, and time0."""

        # Load with secondary time coordinate ('time0' shorter than 'time')
        inst_extra = pysat.Instrument(platform='pysat', name='ndtesting',
                                      num_samples=10, clean_level='clean',
                                      num_extra_time_coords=1,
                                      **self.testing_kwargs)
        inst_extra.load(date=self.ref_time)

        mt = np.zeros(len(inst_extra.index), dtype=bool)
        mt[[0, 2, 4]] = True
        mt_da = xr.DataArray(mt, dims=('time',),
                             coords={'time': inst_extra.data['time']})
        mt0 = np.zeros(inst_extra.data.sizes['time0'], dtype=bool)
        mt0[[1, 3]] = True

        # Dataset & variable masking work cleanly with secondary time0 coord
        assert inst_extra[mt].sizes['time'] == 3
        assert inst_extra[mt_da].sizes['time'] == 3
        assert inst_extra[mt, 'mlt'].shape == (3,)
        assert inst_extra[mt0, 'variable_profiles0'].shape == (2, 5)
        assert inst_extra[0:4, 'mlt'].shape == (4,)

        # Multi-var mask assignment, int->float NaN promotion, string promotion
        inst_extra[mt, ['mlt', 'uts']] = -5.0
        assert np.all(inst_extra[mt, 'mlt'].values == -5.0)
        assert np.all(inst_extra[mt, 'uts'].values == -5.0)
        inst_extra[mt, 'int64_dummy'] = np.nan
        assert np.all(np.isnan(inst_extra[mt, 'int64_dummy'].values))
        inst_extra[mt, 'string_dummy'] = 'longer_label'
        assert np.all(inst_extra[mt, 'string_dummy'].values == 'longer_label')

        # Scalar 0-D DataArray replacement does not inject stray coords
        inst_extra[mt0, 'variable_profiles0'] = inst_extra['mlt'][0]
        assert 'time' not in inst_extra.data['variable_profiles0'].coords

        # Existing 'points' dimension does not collide on N-D boolean mask
        inst_extra.data['grid_pts'] = (('points', 'z'),
                                       np.arange(15.0).reshape(3, 5))
        m_pts = inst_extra.data['grid_pts'] > 10.0
        sel_pts = inst_extra[m_pts, 'grid_pts']
        assert sel_pts.dims == ('_points',)
        assert np.array_equal(sel_pts.values, np.array([11., 12., 13., 14.]))
        return

    def test_boolean_mask_xarray_errors(self):
        """Test informative errors for invalid xarray boolean masks."""

        self.testInst.load(date=self.ref_time)
        bad_len = np.array([True, False, True])
        m_2d = self.testInst['profiles'] > 0

        # Wrong 1-D mask length raises IndexError
        with pytest.raises(IndexError):
            _ = self.testInst[bad_len, 'mlt']
        with pytest.raises(IndexError):
            self.testInst[bad_len, 'mlt'] = -1.0

        # Wrong 2-D numpy mask shape raises IndexError
        with pytest.raises(IndexError):
            _ = self.testInst[np.ones((3, 5), dtype=bool), 'profiles']

        # Mismatched DataArray dimension name raises ValueError
        m_z = self.testInst['z'] > 2
        with pytest.raises(ValueError, match="do not match data dimensions"):
            _ = self.testInst[m_z, 'profiles']

        # Reversed/misaligned DataArray coordinates raise IndexError
        rev_mask = xr.DataArray(
            np.ones(len(self.testInst.index), dtype=bool),
            dims=('time',),
            coords={'time': self.testInst.data['time'].values[::-1]})
        with pytest.raises(IndexError, match="does not match target"):
            _ = self.testInst[rev_mask, 'mlt']

        # Multidimensional mask without single variable raises ValueError
        with pytest.raises(ValueError, match="single data variable"):
            _ = self.testInst[m_2d]
        with pytest.raises(ValueError, match="single data variable"):
            _ = self.testInst[m_2d, ['mlt', 'profiles']]

        # Mask ndim > variable ndim raises ValueError
        with pytest.raises(ValueError, match="exceeds variable dimensionality"):
            _ = self.testInst[np.ones((10, 5), dtype=bool), 'mlt']

        # Unlabeled 1-D mask on non-epoch 2-D variable raises ValueError
        self.testInst.data['xy_var'] = (('x', 'y'), np.zeros((7, 7)))
        with pytest.raises(ValueError, match="without an epoch dimension"):
            _ = self.testInst[np.ones(7, dtype=bool), 'xy_var']

        # Non-tuple boolean mask assignment on xarray raises ValueError
        with pytest.raises(ValueError, match="specifying a data variable"):
            self.testInst[np.ones(len(self.testInst.index), dtype=bool)] = 0.0
        return


class TestBasicsShiftedFileDates(TestBasics):
    """Basic tests for pandas `pysat.Instrument` with shifted file dates."""

    def setup_method(self):
        """Set up the unit test environment for each method."""

        reload(pysat.instruments.pysat_testing)
        self.testInst = pysat.Instrument(platform='pysat', name='testing',
                                         num_samples=10, clean_level='clean',
                                         update_files=True,
                                         mangle_file_dates=True,
                                         strict_time_flag=True,
                                         **self.testing_kwargs)
        self.ref_time = pysat.instruments.pysat_testing._test_dates['']['']
        self.ref_doy = int(self.ref_time.strftime('%j'))
        self.out = None
        return

    def teardown_method(self):
        """Clean up the unit test environment after each method."""

        del self.testInst, self.out, self.ref_time, self.ref_doy
        return


class TestInstGeneral(object):
    """Unit tests for empty instrument objects."""

    def setup_method(self):
        """Set up the unit test environment for each method."""

        self.empty_inst = pysat.Instrument()
        return

    def teardown_method(self):
        """Clean up the unit test environment after each method."""

        del self.empty_inst
        return

    def test_creating_empty_instrument_object(self):
        """Ensure empty Instrument instantiation runs."""

        assert isinstance(self.empty_inst, pysat.Instrument)
        return

    def test_load_empty_instrument_no_files_error(self):
        """Ensure error loading Instrument with no files."""

        # Trying to load when there are no files produces multiple warnings
        # and one Error.
        with warnings.catch_warnings(record=True) as self.war:
            testing.eval_bad_input(self.empty_inst.load, IndexError,
                                   'index 0 is out of bounds')
        estr = ['No files found for Instrument', 'IndexError will not be']
        testing.eval_warnings(self.war, estr, warn_type=[UserWarning,
                                                         DeprecationWarning])
        return

    def test_empty_repr_eval(self):
        """Test that repr functions on empty `Instrument`."""

        self.out = eval(repr(self.empty_inst))
        assert isinstance(self.out, pysat.Instrument)
        assert self.out.platform == ''
        assert self.out.name == ''
        assert self.out.inst_module is None
        return

    @pytest.mark.parametrize("kwargs", [{'platform': 'cnofs'},
                                        {'name': 'ivm'}])
    def test_incorrect_creation_empty_instrument_object(self, kwargs):
        """Ensure instantiation with missing name errors.

        Parameters
        ----------
        kwargs : dict
            Kwargs to pass through for instrument instantiation.

        """

        testing.eval_bad_input(pysat.Instrument, ValueError,
                               'Inputs platform and name must both',
                               input_kwargs=kwargs)
        return

    def test_supplying_instrument_module_requires_name_and_platform(self):
        """Ensure instantiation via inst_module with missing name errors."""

        class Dummy(object):
            pass
        Dummy.name = 'help'

        testing.eval_bad_input(pysat.Instrument, AttributeError,
                               'Supplied module ',
                               input_kwargs={'inst_module': Dummy})
        return

    def test_eq_different_object(self):
        """Test equality using different `pysat.Instrument` objects."""

        obj1 = pysat.Instrument(platform='pysat', name='testing',
                                num_samples=10, clean_level='clean',
                                update_files=True)

        obj2 = pysat.Instrument(platform='pysat', name='ndtesting',
                                num_samples=10, clean_level='clean',
                                update_files=True)
        assert not (obj1 == obj2)
        return


class TestDeprecation(object):
    """Unit test for deprecation warnings."""

    def setup_method(self):
        """Set up the unit test environment for each method."""

        warnings.simplefilter("always", DeprecationWarning)
        self.in_kwargs = {"platform": 'pysat', "name": 'testing',
                          "clean_level": 'clean'}
        self.ref_time = pysat.instruments.pysat_testing._test_dates['']['']
        self.warn_msgs = []
        self.war = ""
        return

    def teardown_method(self):
        """Clean up the unit test environment after each method."""

        reload(pysat.instruments.pysat_testing)
        del self.in_kwargs, self.ref_time, self.warn_msgs, self.war
        return

    def eval_warnings(self):
        """Evaluate the number and message of the raised warnings."""

        # Ensure the minimum number of warnings were raised.
        assert len(self.war) >= len(self.warn_msgs)

        # Test the warning messages, ensuring each attribute is present.
        testing.eval_warnings(self.war, self.warn_msgs)
        return

    # TODO(#1020): Remove test when keyword `use_header` is removed.
    def test_load_use_header(self):
        """Test that user is informed of MetaHeader on load."""

        # Determine the expected warnings
        self.warn_msgs = np.array(["".join(['Meta now contains a class for ',
                                            'global metadata (MetaHeader). ',
                                            'Allowing attachment of global ',
                                            'attributes to Instrument through',
                                            ' `use_header=False` will be ',
                                            'Deprecated in pysat 3.3.0+. ',
                                            'Remove `use_header` kwarg (now ',
                                            'same as `use_header=True`) to ',
                                            'stop this warning.'])])

        # Capture the warnings
        with warnings.catch_warnings(record=True) as self.war:
            test_inst = pysat.Instrument(**self.in_kwargs)
            test_inst.load(date=self.ref_time, use_header=False)

        # Evaluate the warning output
        self.eval_warnings()
        return


class TestBooleanMaskEdgeCases(object):
    """Unit tests for pandas and helper boolean mask edge cases."""

    def setup_method(self):
        """Set up the unit test environment for each method."""

        reload(pysat.instruments.pysat_testing)
        self.testInst = pysat.Instrument(platform='pysat', name='testing',
                                         num_samples=10, clean_level='clean',
                                         update_files=True)
        self.ref_time = pysat.instruments.pysat_testing._test_dates['']['']
        return

    def teardown_method(self):
        """Clean up the unit test environment after each method."""

        del self.testInst, self.ref_time
        return

    def test_pandas_non_unique_index_mask_assignment(self):
        """Test boolean mask assignment isolates rows on non-unique index."""

        inst = pysat.Instrument(platform='pysat', name='testing',
                                num_samples=10, clean_level='clean',
                                non_unique_index=True, strict_time_flag=False)
        inst.load(date=self.ref_time)

        dups = np.where(inst.index.duplicated(keep=False))[0]
        assert len(dups) >= 2, "Expected duplicate timestamps in test data"

        inst['doubleMLT'] = 2.0 * inst['mlt']
        orig = inst['doubleMLT'].values.copy()
        mask = np.zeros(len(inst.index), dtype=bool)
        mask[dups[0]] = True

        inst[mask, 'doubleMLT'] = -999.0
        changed = np.where(inst['doubleMLT'].values != orig)[0]
        assert np.array_equal(changed, np.array([dups[0]])), (
            "Boolean mask modified duplicate-timestamp rows outside mask")
        assert inst[mask, 'doubleMLT'].values[0] == -999.0
        return

    def test_pandas_dataframe_and_dataarray_masks(self):
        """Test 2-D DataFrame mask, non-tuple setitem, and DataArray mask."""

        self.testInst.load(date=self.ref_time)
        raw_mask = np.zeros(len(self.testInst.index), dtype=bool)
        raw_mask[[0, 2, 4]] = True

        # xarray DataArray mask accepted on pandas Instrument
        da_mask = xr.DataArray(raw_mask, dims=('time',))
        assert len(self.testInst[da_mask]) == 3
        assert len(self.testInst[da_mask, 'mlt']) == 3
        self.testInst['doubleMLT'] = 2.0 * self.testInst['mlt']
        self.testInst[da_mask, 'doubleMLT'] = -12.0
        assert np.all(self.testInst[da_mask, 'doubleMLT'].values == -12.0)

        # 2-D boolean DataFrame mask returns DataFrame preserving shape
        df_mask = self.testInst.data[['mlt', 'uts']] > 0
        masked_df = self.testInst[df_mask]
        assert masked_df.shape == self.testInst.data.shape

        # Non-tuple 1-D boolean mask assignment updates rows cleanly
        sub_df = self.testInst.data.loc[raw_mask].copy()
        sub_df['doubleMLT'] = -55.0
        self.testInst[raw_mask] = sub_df
        assert np.all(self.testInst[raw_mask, 'doubleMLT'].values == -55.0)

        # Wrong-length boolean mask raises IndexError on pandas tuple access
        with pytest.raises(IndexError):
            _ = self.testInst[np.array([True, False]), 'mlt']
        return

    @pytest.mark.parametrize("candidate,expected", [
        (True, False),
        (np.bool_(False), False),
        (np.array(True), False),
        ([], False),
        ([[]], False),
        ([0, 1], False),
        (['mlt', 'uts'], False),
        ([True, 1], False),
        ([[True], [True, False]], False),
        (np.array([0, 1], dtype=int), False),
        ([True, False], True),
        ([[True, False], [False, True]], True),
        (np.array([True, False]), True),
        (np.array([], dtype=bool), True),
        (pds.Series([True, False]), True),
        (xr.DataArray([True, False], dims=('time',)), True),
    ])
    def test_is_boolean_mask_helper(self, candidate, expected):
        """Test `_is_boolean_mask` classification on edge cases.

        Parameters
        ----------
        candidate : any
            Candidate indexing key.
        expected : bool
            Expected boolean mask classification.

        """

        assert pysat._instrument._is_boolean_mask(candidate) is expected
        return
