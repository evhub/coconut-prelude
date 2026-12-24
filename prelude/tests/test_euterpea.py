#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2219180d

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_euterpea.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the Euterpea package."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



import cmath  #3 (line in Coconut source)
import itertools  #4 (line in Coconut source)
import math  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude import Just  #9 (line in Coconut source)
from prelude import Right  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import show  #9 (line in Coconut source)
from prelude.base.io import unIO  #10 (line in Coconut source)
from prelude.base.num import Rational  #11 (line in Coconut source)
from prelude.Codec.Midi import MultiTrack  #12 (line in Coconut source)
from prelude.Codec.Midi import NoteOff  #12 (line in Coconut source)
from prelude.Codec.Midi import NoteOn  #12 (line in Coconut source)
from prelude.Codec.Midi import ProgramChange  #12 (line in Coconut source)
from prelude.Codec.Midi import TempoChange  #12 (line in Coconut source)
from prelude.Codec.Midi import TrackEnd  #12 (line in Coconut source)
from prelude.Codec.Midi import toAbsTime  #12 (line in Coconut source)
from prelude.Codec import Wav  #13 (line in Coconut source)
from prelude.Control.Arrow import andThen  #14 (line in Coconut source)
from prelude.Data.Int import Int32  #15 (line in Coconut source)
from prelude.Euterpea import A  #16 (line in Coconut source)
from prelude.Euterpea import Accent  #16 (line in Coconut source)
from prelude.Euterpea import AcousticGrandPiano  #16 (line in Coconut source)
from prelude.Euterpea import Art  #16 (line in Coconut source)
from prelude.Euterpea import BassDrum1  #16 (line in Coconut source)
from prelude.Euterpea import Bss  #16 (line in Coconut source)
from prelude.Euterpea import C  #16 (line in Coconut source)
from prelude.Euterpea import Cello  #16 (line in Coconut source)
from prelude.Euterpea import Cs  #16 (line in Coconut source)
from prelude.Euterpea import CustomInstrument  #16 (line in Coconut source)
from prelude.Euterpea import Diminuendo  #16 (line in Coconut source)
from prelude.Euterpea import Dyn  #16 (line in Coconut source)
from prelude.Euterpea import Ef  #16 (line in Coconut source)
from prelude.Euterpea import Flute  #16 (line in Coconut source)
from prelude.Euterpea import Gs  #16 (line in Coconut source)
from prelude.Euterpea import Loudness  #16 (line in Coconut source)
from prelude.Euterpea import MEvent  #16 (line in Coconut source)
from prelude.Euterpea import MF  #16 (line in Coconut source)
from prelude.Euterpea import OfStdLoudness  #16 (line in Coconut source)
from prelude.Euterpea import Percussion  #16 (line in Coconut source)
from prelude.Euterpea import Ritardando  #16 (line in Coconut source)
from prelude.Euterpea import SigFun  #16 (line in Coconut source)
from prelude.Euterpea import SimpleAveraging  #16 (line in Coconut source)
from prelude.Euterpea import Slurred  #16 (line in Coconut source)
from prelude.Euterpea import Staccato  #16 (line in Coconut source)
from prelude.Euterpea import Tmp  #16 (line in Coconut source)
from prelude.Euterpea import Violin  #16 (line in Coconut source)
from prelude.Euterpea import a  #16 (line in Coconut source)
from prelude.Euterpea import absPitch  #16 (line in Coconut source)
from prelude.Euterpea import addVolume  #16 (line in Coconut source)
from prelude.Euterpea import apToHz  #16 (line in Coconut source)
from prelude.Euterpea import balance  #16 (line in Coconut source)
from prelude.Euterpea import c  #16 (line in Coconut source)
from prelude.Euterpea import changeInstrument  #16 (line in Coconut source)
from prelude.Euterpea import chord  #16 (line in Coconut source)
from prelude.Euterpea import constA  #16 (line in Coconut source)
from prelude.Euterpea import countDown  #16 (line in Coconut source)
from prelude.Euterpea import countTime  #16 (line in Coconut source)
from prelude.Euterpea import countUp  #16 (line in Coconut source)
from prelude.Euterpea import cut  #16 (line in Coconut source)
from prelude.Euterpea import d  #16 (line in Coconut source)
from prelude.Euterpea import delay  #16 (line in Coconut source)
from prelude.Euterpea import delayLine  #16 (line in Coconut source)
from prelude.Euterpea import delayLine1  #16 (line in Coconut source)
from prelude.Euterpea import delayLineT  #16 (line in Coconut source)
from prelude.Euterpea import dqn  #16 (line in Coconut source)
from prelude.Euterpea import dur  #16 (line in Coconut source)
from prelude.Euterpea import e  #16 (line in Coconut source)
from prelude.Euterpea import en  #16 (line in Coconut source)
from prelude.Euterpea import envASR  #16 (line in Coconut source)
from prelude.Euterpea import envCSEnvlpx  #16 (line in Coconut source)
from prelude.Euterpea import envExpon  #16 (line in Coconut source)
from prelude.Euterpea import envExponSeg  #16 (line in Coconut source)
from prelude.Euterpea import envLine  #16 (line in Coconut source)
from prelude.Euterpea import filterBandPass  #16 (line in Coconut source)
from prelude.Euterpea import filterBandPassBW  #16 (line in Coconut source)
from prelude.Euterpea import filterBandStopBW  #16 (line in Coconut source)
from prelude.Euterpea import filterComb  #16 (line in Coconut source)
from prelude.Euterpea import filterHighPass  #16 (line in Coconut source)
from prelude.Euterpea import filterHighPassBW  #16 (line in Coconut source)
from prelude.Euterpea import filterLowPass  #16 (line in Coconut source)
from prelude.Euterpea import filterLowPassBW  #16 (line in Coconut source)
from prelude.Euterpea import forever  #16 (line in Coconut source)
from prelude.Euterpea import fromMidi  #16 (line in Coconut source)
from prelude.Euterpea import g  #16 (line in Coconut source)
from prelude.Euterpea import hn  #16 (line in Coconut source)
from prelude.Euterpea import importFile  #16 (line in Coconut source)
from prelude.Euterpea import instrument  #16 (line in Coconut source)
from prelude.Euterpea import integral  #16 (line in Coconut source)
from prelude.Euterpea import invert  #16 (line in Coconut source)
from prelude.Euterpea import line  #16 (line in Coconut source)
from prelude.Euterpea import line1  #16 (line in Coconut source)
from prelude.Euterpea import lineToList  #16 (line in Coconut source)
from prelude.Euterpea import loopPre  #16 (line in Coconut source)
from prelude.Euterpea import maxSample  #16 (line in Coconut source)
from prelude.Euterpea import milliseconds  #16 (line in Coconut source)
from prelude.Euterpea import noiseBLH  #16 (line in Coconut source)
from prelude.Euterpea import noiseBLI  #16 (line in Coconut source)
from prelude.Euterpea import noiseWhite  #16 (line in Coconut source)
from prelude.Euterpea import note  #16 (line in Coconut source)
from prelude.Euterpea import offset  #16 (line in Coconut source)
from prelude.Euterpea import osc  #16 (line in Coconut source)
from prelude.Euterpea import oscDur  #16 (line in Coconut source)
from prelude.Euterpea import oscFixed  #16 (line in Coconut source)
from prelude.Euterpea import oscI  #16 (line in Coconut source)
from prelude.Euterpea import oscPartials  #16 (line in Coconut source)
from prelude.Euterpea import outFileNorm  #16 (line in Coconut source)
from prelude.Euterpea import pcToInt  #16 (line in Coconut source)
from prelude.Euterpea import pchToHz  #16 (line in Coconut source)
from prelude.Euterpea import perc  #16 (line in Coconut source)
from prelude.Euterpea import perform  #16 (line in Coconut source)
from prelude.Euterpea import perform1Dur  #16 (line in Coconut source)
from prelude.Euterpea import phrase  #16 (line in Coconut source)
from prelude.Euterpea import pitch  #16 (line in Coconut source)
from prelude.Euterpea import pluck  #16 (line in Coconut source)
from prelude.Euterpea import proc  #16 (line in Coconut source)
from prelude.Euterpea import qn  #16 (line in Coconut source)
from prelude.Euterpea import remove  #16 (line in Coconut source)
from prelude.Euterpea import removeZeros  #16 (line in Coconut source)
from prelude.Euterpea import renderSF  #16 (line in Coconut source)
from prelude.Euterpea import rest  #16 (line in Coconut source)
from prelude.Euterpea import restructure  #16 (line in Coconut source)
from prelude.Euterpea import retro  #16 (line in Coconut source)
from prelude.Euterpea import samples  #16 (line in Coconut source)
from prelude.Euterpea import scaleDurations  #16 (line in Coconut source)
from prelude.Euterpea import shiftPitches  #16 (line in Coconut source)
from prelude.Euterpea import sn  #16 (line in Coconut source)
from prelude.Euterpea import tableBessel  #16 (line in Coconut source)
from prelude.Euterpea import tableExpon  #16 (line in Coconut source)
from prelude.Euterpea import tableLinear  #16 (line in Coconut source)
from prelude.Euterpea import tableLinearN  #16 (line in Coconut source)
from prelude.Euterpea import tableSines  #16 (line in Coconut source)
from prelude.Euterpea import tableSines3  #16 (line in Coconut source)
from prelude.Euterpea import tableSinesN  #16 (line in Coconut source)
from prelude.Euterpea import tempo  #16 (line in Coconut source)
from prelude.Euterpea import times  #16 (line in Coconut source)
from prelude.Euterpea import toMidi  #16 (line in Coconut source)
from prelude.Euterpea import toMusic1  #16 (line in Coconut source)
from prelude.Euterpea import trans  #16 (line in Coconut source)
from prelude.Euterpea import transpose  #16 (line in Coconut source)
from prelude.Euterpea import upsample  #16 (line in Coconut source)
from prelude.Euterpea import wn  #16 (line in Coconut source)
from prelude.Euterpea import writeMidi  #16 (line in Coconut source)
from prelude.tests.helpers import raised  #141 (line in Coconut source)

tune = line([c(4, qn), d(4, en), rest(en), e(4, hn)])  #143 (line in Coconut source)


def test_pitches() -> None:  #146 (line in Coconut source)
    assert absPitch((C, 4)) == 60 and pitch(61) == (Cs, 4) and trans(12, (A, 4)) == (A, 5)  #147 (line in Coconut source)
    assert all((absPitch(pitch(n)) == n for n in range(128)))  #148 (line in Coconut source)
    assert pcToInt(Bss) == 13 and C < Cs and show((Ef, 3)) == "(Ef,3)"  #149 (line in Coconut source)
    assert pchToHz((A, 4)) == 440 and apToHz(81) == 880  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pitches)  #146 (line in Coconut source)


def test_showing() -> None:  #153 (line in Coconut source)
    assert show(c(4, qn) + rest(1)) == "Prim (Note (1 % 4) (C,4)) :+: Prim (Rest 1)"  #154 (line in Coconut source)
    assert show(Just(c(4, 1) + d(4, 1) + e(4, 1))) == (  #155 (line in Coconut source)
        "Just ((Prim (Note 1 (C,4)) :+: Prim (Note 1 (D,4))) :+: Prim (Note 1 (E,4)))")  #156 (line in Coconut source)
    assert show(instrument(Flute, rest(1) | rest(2))) == (  #158 (line in Coconut source)
        "Modify (Instrument Flute) (Prim (Rest 1) :=: Prim (Rest 2))")  #159 (line in Coconut source)
    assert show(CustomInstrument("Kazoo")) == "CustomInstrument \"Kazoo\""  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_showing)  #153 (line in Coconut source)


def test_equality() -> None:  #164 (line in Coconut source)
    x, y, z = c(4, qn), d(4, qn), e(4, qn)  #165 (line in Coconut source)
    different = [  #166 (line in Coconut source)
        x, x + y, x | y, y + x, x + y + z, x + (y + z), x + (y | z), (x + y) | z, forever(x), tempo(1, x), tempo(2, x)]  #167 (line in Coconut source)
    assert [one == other for one in different for other in different] == [  #169 (line in Coconut source)
        i == j for i in range(len(different)) for j in range(len(different))]  #170 (line in Coconut source)
    assert len({*different, *different}) == len(different) and x != 3  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_equality)  #164 (line in Coconut source)


def test_structure() -> None:  #175 (line in Coconut source)
    assert dur(tune) == 1 and dur(tempo(2, tune) | rest(qn)) == hn  #176 (line in Coconut source)
    assert lineToList(tune) == [c(4, qn), d(4, en), rest(en), e(4, hn)]  #177 (line in Coconut source)
    assert (isinstance)(raised(lambda: lineToList(c(4, qn))), ValueError)  #178 (line in Coconut source)
    assert tune.__fmap__(lambda x: x) == tune  #179 (line in Coconut source)
    assert removeZeros(retro(tune)) == (e(4, hn) + rest(en) + d(4, en)) + c(4, qn)  #180 (line in Coconut source)
    assert invert(line1([c(4, qn), e(4, qn)])) == line1([c(4, qn), note(qn, (Gs, 3))])  #181 (line in Coconut source)
    assert shiftPitches(2, c(4, qn)) == d(4, qn)  #182 (line in Coconut source)
    assert times(2, c(4, qn)) == line([c(4, qn), c(4, qn)])  #183 (line in Coconut source)
    assert scaleDurations(2, tune) == line([c(4, en), d(4, sn), rest(sn), e(4, qn)])  #184 (line in Coconut source)
    assert changeInstrument(Cello, instrument(Flute, c(4, qn))) == instrument(Cello, c(4, qn))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_structure)  #175 (line in Coconut source)


def test_parts() -> None:  #188 (line in Coconut source)
    def heard(music):  #189 (line in Coconut source)
        return [(ev.eTime, ev.ePitch, ev.eDur) for ev in perform(music)]  #189 (line in Coconut source)


    assert heard(cut(dqn, tune)) == [(0, 60, Rational(1, 2)), (Rational(1, 2), 62, Rational(1, 4))]  #191 (line in Coconut source)
    assert heard(cut(Rational(5, 16), tune))[1] == (Rational(1, 2), 62, Rational(1, 8))  #192 (line in Coconut source)
    assert heard(remove(hn, tune)) == [(0, 64, 1),]  #193 (line in Coconut source)
    assert heard(cut(hn, forever(c(4, qn)))) == heard(times(2, c(4, qn)))  #194 (line in Coconut source)
    assert heard(c(3, wn) & forever(e(4, hn))) == [(0, 64, 1), (0, 48, 2), (1, 64, 1)]  #195 (line in Coconut source)
    assert heard(cut(qn, remove(dqn, forever(line1([c(4, qn), d(4, qn)]))))) == [  #196 (line in Coconut source)
        (0, 62, Rational(1, 4)), (Rational(1, 4), 60, Rational(1, 4))]  #197 (line in Coconut source)
    assert dur(forever(tune)) == math.inf  #199 (line in Coconut source)
    assert (isinstance)(raised(lambda: perform(forever(tune))), ValueError)  #200 (line in Coconut source)
# what's cut and what's removed are all of it
    assert dur(cut(dqn, tune)) + dur(remove(dqn, tune)) == dur(tune)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parts)  #188 (line in Coconut source)


def test_performing() -> None:  #205 (line in Coconut source)
    assert perform(tempo(2, transpose(12, instrument(Flute, c(4, qn))))) == [  #206 (line in Coconut source)
        MEvent(Rational(0), Flute, 72, Rational(1, 4), 127),]  #207 (line in Coconut source)
    assert [ev.eVol for ev in perform(addVolume(50, c(4, qn)) + addVolume(60, d(4, qn)))] == [50, 60]  #209 (line in Coconut source)
    four = line([c(4, qn), c(4, qn), c(4, qn), c(4, qn)])  #210 (line in Coconut source)

    @_coconut_tco  #212 (line in Coconut source)
    def with_(*attributes):  #212 (line in Coconut source)
        return _coconut_tail_call_of(perform)(phrase(attributes, four))  #212 (line in Coconut source)


    assert [ev.eVol for ev in with_(Dyn(OfStdLoudness(MF)))] == [90,] * 4  #214 (line in Coconut source)
    assert [ev.eVol for ev in with_(Dyn(Loudness(40)), Dyn(Accent(Rational(3, 2))))] == [60,] * 4  #215 (line in Coconut source)
    assert [ev.eVol for ev in with_(Dyn(Diminuendo(Rational(1, 2))))] == [127, 111, 95, 79]  #216 (line in Coconut source)
    assert [ev.eDur for ev in with_(Art(Staccato(hn)))] == [Rational(1, 4),] * 4  #217 (line in Coconut source)
    assert [ev.eDur for ev in with_(Art(Slurred(2)))] == [1, 1, 1, Rational(1, 2)]  #218 (line in Coconut source)
    slower = with_(Tmp(Ritardando(Rational(1, 2))))  #219 (line in Coconut source)
    assert slower[0].eTime == 0 and slower[-1].eTime + slower[-1].eDur == 3  #220 (line in Coconut source)
    assert perform1Dur(toMusic1(phrase([Tmp(Ritardando(Rational(1, 2))),], four)))[1] == 3  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_performing)  #205 (line in Coconut source)


def test_deep_music() -> None:  #224 (line in Coconut source)
# however it's nested
    long = reduce((_coconut.operator.add), [c(4, sn),] * 20000)  #226 (line in Coconut source)
    same = reduce((_coconut.operator.add), [c(4, sn),] * 20000)  #227 (line in Coconut source)
    assert long == same and hash(long) == hash(same) and long != same + rest(1)  #228 (line in Coconut source)
    assert dur(long) == 1250 and dur(line([c(4, sn),] * 20000)) == 1250  #229 (line in Coconut source)
    assert len(perform(long)) == 20000  #230 (line in Coconut source)
    assert dur(cut(100, long.__fmap__(_coconut_partial(trans, 1)))) == 100  #231 (line in Coconut source)
    assert len(show(long)) > 100000  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deep_music)  #224 (line in Coconut source)


def test_writing_midi(tmp_path) -> None:  #235 (line in Coconut source)
    path = str(tmp_path / "tune.mid")  #236 (line in Coconut source)
    unIO(writeMidi(path, instrument(Flute, tune)))  #237 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(importFile(path))  #238 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #239 (line in Coconut source)
    if TYPE_CHECKING:  #239 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #239 (line in Coconut source)
        _coconut_match_set_name_midi = _coconut_sentinel  #239 (line in Coconut source)
        midi = _coconut_sentinel  #239 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #239 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #239 (line in Coconut source)
            _coconut_match_set_name_midi = _coconut_match_temp_0[0]  #239 (line in Coconut source)
            _coconut_case_match_check_0 = True  #239 (line in Coconut source)
    if _coconut_case_match_check_0:  #239 (line in Coconut source)
        midi = _coconut_match_set_name_midi  #239 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #239 (line in Coconut source)
        assert toAbsTime(midi.tracks[0]) == [  #240 (line in Coconut source)
            (0, ProgramChange(4, 73)), (0, TempoChange(500000)),  #241 (line in Coconut source)
            (0, NoteOn(4, 60, 127)), (96, NoteOff(4, 60, 127)),  #242 (line in Coconut source)
            (96, NoteOn(4, 62, 127)), (144, NoteOff(4, 62, 127)),  #243 (line in Coconut source)
            (192, NoteOn(4, 64, 127)), (384, NoteOff(4, 64, 127)), (480, TrackEnd())]  #244 (line in Coconut source)
        assert perform(fromMidi(midi)) == perform(instrument(Flute, tune))  #246 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #247 (line in Coconut source)
        if TYPE_CHECKING:  #247 (line in Coconut source)
            other = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #247 (line in Coconut source)
            try: assert not _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right)  #247 (line in Coconut source)
            finally: pass  #247 (line in Coconut source)
        other = _coconut_case_match_to_0  #247 (line in Coconut source)
        assert False, other  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_writing_midi)  #235 (line in Coconut source)


def test_reading_midi() -> None:  #251 (line in Coconut source)
    beat = times(4, perc(BassDrum1, en) + rest(en))  #252 (line in Coconut source)
    song = instrument(Cello, tune) | beat | instrument(CustomInstrument("Violin (first)"), g(5, wn))  #253 (line in Coconut source)
    midi = toMidi(perform(song))  #254 (line in Coconut source)
    assert midi.fileType == MultiTrack()  #255 (line in Coconut source)
    assert {m.channel for track in midi.tracks for _, m in track if (isinstance)(m, NoteOn)} == {0, 1, 9}  #256 (line in Coconut source)
    key = lambda ev: (ev.eTime, ev.ePitch)  #257 (line in Coconut source)
    back = sorted(perform(fromMidi(midi)), key=key)  #258 (line in Coconut source)
    assert [(ev.eTime, ev.ePitch, ev.eDur) for ev in back] == [  #259 (line in Coconut source)
        (ev.eTime, ev.ePitch, ev.eDur) for ev in sorted(perform(song), key=key)]  #260 (line in Coconut source)
    assert {ev.eInst for ev in back} == {Cello, Percussion, Violin}  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reading_midi)  #251 (line in Coconut source)


def test_tempo_changes() -> None:  #265 (line in Coconut source)
    from prelude.Codec.Midi import Midi  #266 (line in Coconut source)
    from prelude.Codec.Midi import SingleTrack  #266 (line in Coconut source)
    from prelude.Codec.Midi import TicksPerBeat  #266 (line in Coconut source)

    midi = Midi(SingleTrack(), TicksPerBeat(1), [[  #268 (line in Coconut source)
        (0, NoteOn(0, 60, 1)), (1, NoteOn(0, 60, 0)),  #269 (line in Coconut source)
        (0, TempoChange(1000000)), (0, NoteOn(0, 62, 1)), (2, NoteOff(0, 62, 1)),  #270 (line in Coconut source)
        (0, TempoChange(250000)), (0, NoteOn(0, 64, 1)), (4, TrackEnd())],])  #271 (line in Coconut source)
    assert [(ev.eTime, ev.eDur) for ev in perform(fromMidi(midi))] == [  #273 (line in Coconut source)
        (0, Rational(1, 2)), (Rational(1, 2), 2), (Rational(5, 2), 1)]  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tempo_changes)  #265 (line in Coconut source)


def test_restructuring() -> None:  #278 (line in Coconut source)
# melodies and chords, from notes that are only at once
    notes = chord([offset(hn, e(4, hn)), c(4, qn), offset(qn, d(4, qn)), offset(hn, g(4, hn))])  #280 (line in Coconut source)
    assert restructure(notes) == chord([  #281 (line in Coconut source)
        instrument(AcousticGrandPiano, line1([  #282 (line in Coconut source)
            addVolume(127, c(4, qn)), addVolume(127, d(4, qn)), addVolume(127, e(4, hn) | g(4, hn))])),])  #283 (line in Coconut source)
    assert perform(restructure(tune)) == perform(tune)  #286 (line in Coconut source)


# Sound:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_restructuring)  #278 (line in Coconut source)


def taken(sf, n, xs=None, rate=1000.0):  #292 (line in Coconut source)
    return list(_coconut_iter_getitem(sf.run(rate, iter((itertools.repeat(()) if xs is None else xs))), _coconut.slice(None, n)))  #292 (line in Coconut source)



def test_signals() -> None:  #295 (line in Coconut source)
    assert taken(countUp, 3) == [0, 1, 2] and taken(countDown(3), 2) == [3, 2]  #296 (line in Coconut source)
    assert taken(integral, 3, [1000, 2000, 3000]) == [0, 1, 3]  #297 (line in Coconut source)
    assert taken(delay(0), 3, [1, 2, 3]) == [0, 1, 2]  #298 (line in Coconut source)
    assert taken(1 - countUp * 2, 3) == [1, -1, -3]  #299 (line in Coconut source)
    assert taken(countUp + countUp.__fmap__((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))), 3) == [0, 11, 22]  #300 (line in Coconut source)
    assert taken(andThen(countUp, delay(7)), 3) == [7, 0, 1]  #301 (line in Coconut source)

    def added(pair: (_coconut.typing.Tuple[int, int])) -> (_coconut.typing.Tuple[int, int]):  #303 (line in Coconut source)
        return (sum(pair), sum(pair))  #303 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(added, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #303 (line in Coconut source)


    assert taken(loopPre(0, SigFun.__arr__(added)), 4, [1, 2, 3, 4]) == [1, 3, 6, 10]  #305 (line in Coconut source)
    assert taken(upsample(countUp, 250.0), 9) == [0,] * 4 + [1,] * 4 + [2,]  #306 (line in Coconut source)
    assert (isinstance)(raised(lambda: taken(upsample(countUp, 2000.0), 1)), ValueError)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_signals)  #295 (line in Coconut source)


def test_proc() -> None:  #310 (line in Coconut source)
    @proc  #311 (line in Coconut source)
    async def together(x: int) -> (_coconut.typing.Tuple[int, int, float]):  #312 (line in Coconut source)
        before = await delay(0)(x)  #313 (line in Coconut source)
        total = await integral(before)  #314 (line in Coconut source)
        return (x, before, total)  #315 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(together, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "float": lambda: float})  #311 (line in Coconut source)


    assert taken(together, 3, [1000, 2000, 3000]) == [(1000, 0, 0), (2000, 1000, 0), (3000, 2000, 1)]  #317 (line in Coconut source)
# what needs only part of its input so far gives the same as when it's run by itself
    filters = [  #319 (line in Coconut source)
        osc(tableSines(64, [1,]), 0.25), oscI(tableSines(64, [1,]), 0), noiseBLI(1), noiseBLH(1), delayLine(0.003),  #320 (line in Coconut source)
        delayLineT(4, tableLinear(4, 0, [(1, 1),])), upsample(integral, 100.0)]  #321 (line in Coconut source)
    xs = [50 + 10 * i for i in range(40)]  #323 (line in Coconut source)

    _coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #325 (line in Coconut source)

    def by_moments(sf: SigFun[float, _coconut_typevar_X_0]) -> SigFun[float, _coconut_typevar_X_0]:  #325 (line in Coconut source)
        @proc  #326 (line in Coconut source)
        async def moment(x: float) -> _coconut_typevar_X_0:  #327 (line in Coconut source)
            return await sf(x)  #328 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(moment, None, lambda: {"float": lambda: float, "_coconut_typevar_X_0": lambda: _coconut_typevar_X_0})  #326 (line in Coconut source)


        return moment  #330 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(by_moments, None, lambda: {"SigFun": lambda: SigFun, "float": lambda: float, "_coconut_typevar_X_0": lambda: _coconut_typevar_X_0})  #325 (line in Coconut source)


    assert [taken(by_moments(sf), 40, xs) for sf in filters] == [taken(sf, 40, xs) for sf in filters]  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_proc)  #310 (line in Coconut source)


def test_tables() -> None:  #335 (line in Coconut source)
    assert tableLinear(4, 0, [(0.5, 1), (0.5, 0)]).samples == [0, 0.5, 1, 0.5, 0]  #336 (line in Coconut source)
    assert tableLinearN(4, 0, [(1, 4), (1, 0)]).samples == [0, 0.5, 1, 0.5, 0]  #337 (line in Coconut source)
    assert tableSines(4, [2,]).samples == pytest.approx([0, 2, 0, -2, 0])  #338 (line in Coconut source)
    assert tableSinesN(4, [2,]).samples == pytest.approx([0, 1, 0, -1, 0])  #339 (line in Coconut source)
    assert tableSines3(4, [(1, 1, 90),]).samples == pytest.approx([1, 0, -1, 0, 1])  #340 (line in Coconut source)
    expon = tableExpon(4, 1, [(1, 2),]).samples  #341 (line in Coconut source)
    assert expon[0] == 1 and expon[2] == pytest.approx(1 + (math.exp(0.5) - 1) / (math.e - 1))  #342 (line in Coconut source)
    assert tableBessel(4, 3).samples[0] == 0  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tables)  #335 (line in Coconut source)


def loudness(sf, freq, rate=8000.0) -> float:  #346 (line in Coconut source)
    """How much of a frequency there is in a second of a signal, after it has settled."""  #347 (line in Coconut source)
    xs = taken(sf, 8000, rate=rate)[4000:]  #348 (line in Coconut source)
    return 2 * abs(sum((x * cmath.exp(-2j * math.pi * freq * i / rate) for i, x in enumerate(xs)))) / len(xs)  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loudness)  #346 (line in Coconut source)


def test_oscillators() -> None:  #352 (line in Coconut source)
    sine = tableSinesN(4096, [1,])  #353 (line in Coconut source)
    assert taken(oscFixed(100), 8) == pytest.approx([math.sin(2 * math.pi * 0.1 * (i + 2)) for i in range(8)])  #354 (line in Coconut source)
    assert loudness(andThen(constA(440), osc(sine, 0)), 440) == pytest.approx(1, abs=0.01)  #355 (line in Coconut source)
    assert loudness(andThen(constA((200, 2)), oscPartials(sine, 0)), 400) == pytest.approx(0.5, abs=0.01)  #356 (line in Coconut source)
    assert taken(oscDur(tableLinear(4, 0, [(1, 1),]), 0.002, 0.004), 8) == [0, 0, 0, 0.25, 0.5, 0.75, 0.75, 0.75]  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_oscillators)  #352 (line in Coconut source)


def test_filters() -> None:  #360 (line in Coconut source)
    def filtered(sf, *settings):  #361 (line in Coconut source)
        return [loudness(oscFixed(freq).__fmap__(lambda x: (x, *settings)).__andThen__(sf), freq) for freq in (100, 1000, 3000)]  #362 (line in Coconut source)


    low, _, high = filtered(filterLowPass, 500)  #365 (line in Coconut source)
    assert low > 0.9 and high < 0.3  #366 (line in Coconut source)
    low2, _, high2 = filtered(filterHighPass, 500)  #367 (line in Coconut source)
    assert low2 < 0.3 and high2 > 0.7  #368 (line in Coconut source)
    low3, mid3, high3 = filtered(filterBandPass(1), 1000, 100)  #369 (line in Coconut source)
    assert mid3 == pytest.approx(1, abs=0.05) and low3 < 0.1 and high3 < 0.1  #370 (line in Coconut source)
    low4, _, high4 = filtered(filterLowPassBW, 1000)  #371 (line in Coconut source)
    assert low4 == pytest.approx(1, abs=0.01) and high4 < 0.05  #372 (line in Coconut source)
    low5, _, high5 = filtered(filterHighPassBW, 1000)  #373 (line in Coconut source)
    assert low5 < 0.05 and high5 == pytest.approx(1, abs=0.05)  #374 (line in Coconut source)
    low6, mid6, high6 = filtered(filterBandPassBW, 1000, 100)  #375 (line in Coconut source)
    assert low6 < 0.1 and mid6 == pytest.approx(1, abs=0.01) and high6 < 0.1  #376 (line in Coconut source)
    low7, mid7, high7 = filtered(filterBandStopBW, 1000, 100)  #377 (line in Coconut source)
    assert low7 > 0.95 and mid7 < 0.01 and high7 > 0.95  #378 (line in Coconut source)
    assert taken(filterComb(0.002), 7, [(1, 1),] + [(0, 1),] * 9)[3] == 1  #379 (line in Coconut source)
    balanced = oscFixed(100).__fmap__(lambda x: (x * 0.1, x)).__andThen__(balance(10))  #380 (line in Coconut source)
    assert loudness(balanced, 100) == pytest.approx(1, abs=0.05)  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filters)  #360 (line in Coconut source)


def test_delays() -> None:  #384 (line in Coconut source)
    assert taken(delayLine(0.002), 5, [1, 2, 3, 4, 5]) == [0, 0, 0, 1, 2]  #385 (line in Coconut source)
    assert taken(delayLine1(0.003), 5, [(1, 0), (2, 0), (3, 0.001), (4, 0.001), (5, 0.003)]) == [0, 1, 1, 2, 1]  #386 (line in Coconut source)
    string = taken(pluck(tableSinesN(256, [1,] * 16), 10, SimpleAveraging()), 2000)  #387 (line in Coconut source)
    assert max(map(abs, string[:100])) > 0.95 and 0 < max(map(abs, string[-100:])) < 0.9  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_delays)  #384 (line in Coconut source)


def test_noise() -> None:  #391 (line in Coconut source)
    noise = taken(noiseWhite(42), 5000)  #392 (line in Coconut source)
    assert noise == taken(noiseWhite(42), 5000) and noise != taken(noiseWhite(43), 5000)  #393 (line in Coconut source)
    assert -1 <= min(noise) < -0.9 and 0.9 < max(noise) <= 1 and abs(sum(noise)) < 200  #394 (line in Coconut source)
    held = taken(noiseBLH(1), 20, itertools.repeat(100))  #395 (line in Coconut source)
    assert len(set(held[:10])) == 1 and held[9] != held[10]  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_noise)  #391 (line in Coconut source)


def test_envelopes() -> None:  #399 (line in Coconut source)
    assert taken(envLine(0, 0.01, 1), 3) == pytest.approx([0, 0.1, 0.2])  #400 (line in Coconut source)
    assert taken(envExpon(1, 0.002, 4), 3) == pytest.approx([1, 2, 4])  #401 (line in Coconut source)
    assert taken(envASR(0.002, 0.006, 0.002), 8) == pytest.approx([0, 0.5, 1, 1, 1, 0.5, 0, 0])  #402 (line in Coconut source)
    assert taken(envExponSeg([1, 4, 1], [0.002, 0.001]), 5) == pytest.approx([1, 2, 4, 1, 1])  #403 (line in Coconut source)
    shaped = taken(envCSEnvlpx(0.01, 0.1, 0.01, tableLinear(64, 0, [(1, 1),]), 0.5, 0.01), 100)  #404 (line in Coconut source)
    assert shaped[0] == 0 and 0.8 < max(shaped) < 1 and shaped[89] == pytest.approx(max(shaped) / 2, abs=0.02)  #405 (line in Coconut source)
    assert shaped[99] == pytest.approx(shaped[89] / 100, rel=0.05)  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_envelopes)  #399 (line in Coconut source)


def test_events() -> None:  #409 (line in Coconut source)
    assert [i for i, ev in enumerate(taken(milliseconds, 10, rate=4000.0)) if ev != nothing] == [0, 4, 8]  #410 (line in Coconut source)
    assert [i for i, ev in enumerate(taken(countTime(2, samples), 7)) if ev != nothing] == [2, 4, 6]  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_events)  #409 (line in Coconut source)


def test_rendering(tmp_path) -> None:  #414 (line in Coconut source)
    def beep(_d, n, volume, _):  #415 (line in Coconut source)
        return oscFixed(apToHz(n)) * (volume / 127) * constA(1)  #415 (line in Coconut source)


    seconds_, sound = renderSF(  #417 (line in Coconut source)
        times(2, a(4, en)) | offset(qn, addVolume(127, a(5, en)).__fmap__(_coconut.operator.itemgetter((0)))), [(AcousticGrandPiano, beep),])  #418 (line in Coconut source)
    assert seconds_ == 0.75, _coconut_assert_msg('seconds_ == 0.75', 'seconds_', seconds_)  #420 (line in Coconut source)
    xs = taken(sound, 8000, rate=8000.0)  #421 (line in Coconut source)
    assert xs[:2000] == taken(oscFixed(440), 2000, rate=8000.0)  #422 (line in Coconut source)
# (the second note starts again)
    assert xs[2000:4000] == xs[:2000] and xs[4000:6000] == taken(oscFixed(880), 2000, rate=8000.0)  #424 (line in Coconut source)
    assert set(xs[6000:]) == {0}  #425 (line in Coconut source)
    assert (isinstance)(raised(lambda: renderSF(instrument(Flute, a(4, en)), [(AcousticGrandPiano, beep),])), ValueError)  #426 (line in Coconut source)

    path = str(tmp_path / "a.wav")  #428 (line in Coconut source)
    stereo = lift(_coconut_comma_op)(lambda x: x, lambda x: -3 * x)  #429 (line in Coconut source)
    unIO(outFileNorm(path, 0.1, oscFixed(440).__fmap__(stereo), 8000.0))  #430 (line in Coconut source)
    _coconut_case_match_to_1 = unIO(Wav.importFile(Int32, path))  #431 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #432 (line in Coconut source)
    if TYPE_CHECKING:  #432 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #432 (line in Coconut source)
        _coconut_match_set_name_audio = _coconut_sentinel  #432 (line in Coconut source)
        audio = _coconut_sentinel  #432 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right):  #432 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #432 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #432 (line in Coconut source)
            _coconut_match_set_name_audio = _coconut_match_temp_1[0]  #432 (line in Coconut source)
            _coconut_case_match_check_1 = True  #432 (line in Coconut source)
    if _coconut_case_match_check_1:  #432 (line in Coconut source)
        audio = _coconut_match_set_name_audio  #432 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #432 (line in Coconut source)
        assert (audio.sampleRate, audio.channelNumber, len(audio.sampleData)) == (8000, 2, 1600)  #433 (line in Coconut source)
        loudest = max(audio.sampleData) / 2**31  #434 (line in Coconut source)
        assert loudest == pytest.approx(0.999, abs=0.001)  #435 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #436 (line in Coconut source)
        if TYPE_CHECKING:  #436 (line in Coconut source)
            other = _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #436 (line in Coconut source)
            try: assert not _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right)  #436 (line in Coconut source)
            finally: pass  #436 (line in Coconut source)
        other = _coconut_case_match_to_1  #436 (line in Coconut source)
        assert False, other  #437 (line in Coconut source)
    assert maxSample(0.1, oscFixed(440) * 2, 8000.0) == pytest.approx(2, abs=0.01)  #438 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rendering)  #414 (line in Coconut source)
