#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x850847d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_euterpea.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the Euterpea package."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
import prelude.Codec.Wav as Wav  #21 (line in Coconut source)
from prelude.Control.Arrow import andThen  #22 (line in Coconut source)
from prelude.Data.Int import Int32  #23 (line in Coconut source)
from prelude.Euterpea import A  #24 (line in Coconut source)
from prelude.Euterpea import Accent  #24 (line in Coconut source)
from prelude.Euterpea import AcousticGrandPiano  #24 (line in Coconut source)
from prelude.Euterpea import Art  #24 (line in Coconut source)
from prelude.Euterpea import BassDrum1  #24 (line in Coconut source)
from prelude.Euterpea import Bss  #24 (line in Coconut source)
from prelude.Euterpea import C  #24 (line in Coconut source)
from prelude.Euterpea import Cello  #24 (line in Coconut source)
from prelude.Euterpea import Cs  #24 (line in Coconut source)
from prelude.Euterpea import CustomInstrument  #24 (line in Coconut source)
from prelude.Euterpea import Diminuendo  #24 (line in Coconut source)
from prelude.Euterpea import Dyn  #24 (line in Coconut source)
from prelude.Euterpea import Ef  #24 (line in Coconut source)
from prelude.Euterpea import Flute  #24 (line in Coconut source)
from prelude.Euterpea import Gs  #24 (line in Coconut source)
from prelude.Euterpea import Loudness  #24 (line in Coconut source)
from prelude.Euterpea import MEvent  #24 (line in Coconut source)
from prelude.Euterpea import MF  #24 (line in Coconut source)
from prelude.Euterpea import OfStdLoudness  #24 (line in Coconut source)
from prelude.Euterpea import Percussion  #24 (line in Coconut source)
from prelude.Euterpea import Ritardando  #24 (line in Coconut source)
from prelude.Euterpea import SigFun  #24 (line in Coconut source)
from prelude.Euterpea import SimpleAveraging  #24 (line in Coconut source)
from prelude.Euterpea import Slurred  #24 (line in Coconut source)
from prelude.Euterpea import Staccato  #24 (line in Coconut source)
from prelude.Euterpea import Tmp  #24 (line in Coconut source)
from prelude.Euterpea import Violin  #24 (line in Coconut source)
from prelude.Euterpea import a  #24 (line in Coconut source)
from prelude.Euterpea import absPitch  #24 (line in Coconut source)
from prelude.Euterpea import addVolume  #24 (line in Coconut source)
from prelude.Euterpea import apToHz  #24 (line in Coconut source)
from prelude.Euterpea import balance  #24 (line in Coconut source)
from prelude.Euterpea import c  #24 (line in Coconut source)
from prelude.Euterpea import changeInstrument  #24 (line in Coconut source)
from prelude.Euterpea import chord  #24 (line in Coconut source)
from prelude.Euterpea import constA  #24 (line in Coconut source)
from prelude.Euterpea import countDown  #24 (line in Coconut source)
from prelude.Euterpea import countTime  #24 (line in Coconut source)
from prelude.Euterpea import countUp  #24 (line in Coconut source)
from prelude.Euterpea import cut  #24 (line in Coconut source)
from prelude.Euterpea import d  #24 (line in Coconut source)
from prelude.Euterpea import delay  #24 (line in Coconut source)
from prelude.Euterpea import delayLine  #24 (line in Coconut source)
from prelude.Euterpea import delayLine1  #24 (line in Coconut source)
from prelude.Euterpea import delayLineT  #24 (line in Coconut source)
from prelude.Euterpea import dqn  #24 (line in Coconut source)
from prelude.Euterpea import dur  #24 (line in Coconut source)
from prelude.Euterpea import e  #24 (line in Coconut source)
from prelude.Euterpea import en  #24 (line in Coconut source)
from prelude.Euterpea import envASR  #24 (line in Coconut source)
from prelude.Euterpea import envCSEnvlpx  #24 (line in Coconut source)
from prelude.Euterpea import envExpon  #24 (line in Coconut source)
from prelude.Euterpea import envExponSeg  #24 (line in Coconut source)
from prelude.Euterpea import envLine  #24 (line in Coconut source)
from prelude.Euterpea import filterBandPass  #24 (line in Coconut source)
from prelude.Euterpea import filterBandPassBW  #24 (line in Coconut source)
from prelude.Euterpea import filterBandStopBW  #24 (line in Coconut source)
from prelude.Euterpea import filterComb  #24 (line in Coconut source)
from prelude.Euterpea import filterHighPass  #24 (line in Coconut source)
from prelude.Euterpea import filterHighPassBW  #24 (line in Coconut source)
from prelude.Euterpea import filterLowPass  #24 (line in Coconut source)
from prelude.Euterpea import filterLowPassBW  #24 (line in Coconut source)
from prelude.Euterpea import forever  #24 (line in Coconut source)
from prelude.Euterpea import fromMidi  #24 (line in Coconut source)
from prelude.Euterpea import g  #24 (line in Coconut source)
from prelude.Euterpea import hn  #24 (line in Coconut source)
from prelude.Euterpea import importFile  #24 (line in Coconut source)
from prelude.Euterpea import instrument  #24 (line in Coconut source)
from prelude.Euterpea import integral  #24 (line in Coconut source)
from prelude.Euterpea import invert  #24 (line in Coconut source)
from prelude.Euterpea import line  #24 (line in Coconut source)
from prelude.Euterpea import line1  #24 (line in Coconut source)
from prelude.Euterpea import lineToList  #24 (line in Coconut source)
from prelude.Euterpea import loopPre  #24 (line in Coconut source)
from prelude.Euterpea import maxSample  #24 (line in Coconut source)
from prelude.Euterpea import milliseconds  #24 (line in Coconut source)
from prelude.Euterpea import noiseBLH  #24 (line in Coconut source)
from prelude.Euterpea import noiseBLI  #24 (line in Coconut source)
from prelude.Euterpea import noiseWhite  #24 (line in Coconut source)
from prelude.Euterpea import note  #24 (line in Coconut source)
from prelude.Euterpea import offset  #24 (line in Coconut source)
from prelude.Euterpea import osc  #24 (line in Coconut source)
from prelude.Euterpea import oscDur  #24 (line in Coconut source)
from prelude.Euterpea import oscFixed  #24 (line in Coconut source)
from prelude.Euterpea import oscI  #24 (line in Coconut source)
from prelude.Euterpea import oscPartials  #24 (line in Coconut source)
from prelude.Euterpea import outFileNorm  #24 (line in Coconut source)
from prelude.Euterpea import pcToInt  #24 (line in Coconut source)
from prelude.Euterpea import pchToHz  #24 (line in Coconut source)
from prelude.Euterpea import perc  #24 (line in Coconut source)
from prelude.Euterpea import perform  #24 (line in Coconut source)
from prelude.Euterpea import perform1Dur  #24 (line in Coconut source)
from prelude.Euterpea import phrase  #24 (line in Coconut source)
from prelude.Euterpea import pitch  #24 (line in Coconut source)
from prelude.Euterpea import pluck  #24 (line in Coconut source)
from prelude.Euterpea import proc  #24 (line in Coconut source)
from prelude.Euterpea import qn  #24 (line in Coconut source)
from prelude.Euterpea import remove  #24 (line in Coconut source)
from prelude.Euterpea import removeZeros  #24 (line in Coconut source)
from prelude.Euterpea import renderSF  #24 (line in Coconut source)
from prelude.Euterpea import rest  #24 (line in Coconut source)
from prelude.Euterpea import restructure  #24 (line in Coconut source)
from prelude.Euterpea import retro  #24 (line in Coconut source)
from prelude.Euterpea import samples  #24 (line in Coconut source)
from prelude.Euterpea import scaleDurations  #24 (line in Coconut source)
from prelude.Euterpea import shiftPitches  #24 (line in Coconut source)
from prelude.Euterpea import sn  #24 (line in Coconut source)
from prelude.Euterpea import tableBessel  #24 (line in Coconut source)
from prelude.Euterpea import tableExpon  #24 (line in Coconut source)
from prelude.Euterpea import tableLinear  #24 (line in Coconut source)
from prelude.Euterpea import tableLinearN  #24 (line in Coconut source)
from prelude.Euterpea import tableSines  #24 (line in Coconut source)
from prelude.Euterpea import tableSines3  #24 (line in Coconut source)
from prelude.Euterpea import tableSinesN  #24 (line in Coconut source)
from prelude.Euterpea import tempo  #24 (line in Coconut source)
from prelude.Euterpea import times  #24 (line in Coconut source)
from prelude.Euterpea import toMidi  #24 (line in Coconut source)
from prelude.Euterpea import toMusic1  #24 (line in Coconut source)
from prelude.Euterpea import trans  #24 (line in Coconut source)
from prelude.Euterpea import transpose  #24 (line in Coconut source)
from prelude.Euterpea import upsample  #24 (line in Coconut source)
from prelude.Euterpea import wn  #24 (line in Coconut source)
from prelude.Euterpea import writeMidi  #24 (line in Coconut source)
from prelude.tests.helpers import raised  #149 (line in Coconut source)

tune = line([c(4, qn), d(4, en), rest(en), e(4, hn)])  #151 (line in Coconut source)


def test_pitches() -> None:  #154 (line in Coconut source)
    assert (  #155 (line in Coconut source)
        absPitch((C, 4)) == 60 and pitch(61) == (Cs, 4) and trans(12, (A, 4)) == (A, 5))  #156 (line in Coconut source)
    assert all((absPitch(pitch(n)) == n for n in range(128)))  #158 (line in Coconut source)
    assert pcToInt(Bss) == 13 and C < Cs and show((Ef, 3)) == "(Ef,3)"  #159 (line in Coconut source)
    assert pchToHz((A, 4)) == 440 and apToHz(81) == 880  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pitches)  #154 (line in Coconut source)


def test_showing() -> None:  #163 (line in Coconut source)
    assert show(c(4, qn) + rest(1)) == "Prim (Note (1 % 4) (C,4)) :+: Prim (Rest 1)"  #164 (line in Coconut source)
    assert show(Just(c(4, 1) + d(4, 1) + e(4, 1))) == (  #165 (line in Coconut source)
        "Just ((Prim (Note 1 (C,4)) :+: Prim (Note 1 (D,4))) :+: Prim (Note 1 (E,4)))")  #166 (line in Coconut source)
    assert show(instrument(Flute, rest(1) | rest(2))) == (  #168 (line in Coconut source)
        "Modify (Instrument Flute) (Prim (Rest 1) :=: Prim (Rest 2))")  #169 (line in Coconut source)
    assert show(CustomInstrument("Kazoo")) == "CustomInstrument \"Kazoo\""  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_showing)  #163 (line in Coconut source)


def test_equality() -> None:  #174 (line in Coconut source)
    x, y, z = c(4, qn), d(4, qn), e(4, qn)  #175 (line in Coconut source)
    different = [  #176 (line in Coconut source)
        x,  #177 (line in Coconut source)
        x + y,  #178 (line in Coconut source)
        x | y,  #179 (line in Coconut source)
        y + x,  #180 (line in Coconut source)
        x + y + z,  #181 (line in Coconut source)
        x + (y + z),  #182 (line in Coconut source)
        x + (y | z),  #183 (line in Coconut source)
        (x + y) | z,  #184 (line in Coconut source)
        forever(x),  #185 (line in Coconut source)
        tempo(1, x),  #186 (line in Coconut source)
        tempo(2, x)]  #187 (line in Coconut source)
    assert [one == other for one in different for other in different] == [  #189 (line in Coconut source)
        i == j for i in range(len(different)) for j in range(len(different))]  #190 (line in Coconut source)
    assert len({*different, *different}) == len(different) and x != 3  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_equality)  #174 (line in Coconut source)


def test_structure() -> None:  #195 (line in Coconut source)
    assert dur(tune) == 1 and dur(tempo(2, tune) | rest(qn)) == hn  #196 (line in Coconut source)
    assert lineToList(tune) == [c(4, qn), d(4, en), rest(en), e(4, hn)]  #197 (line in Coconut source)
    assert (isinstance)(raised(lambda: lineToList(c(4, qn))), ValueError)  #198 (line in Coconut source)
    assert tune.__fmap__(lambda x: x) == tune  #199 (line in Coconut source)
    assert removeZeros(retro(tune)) == (e(4, hn) + rest(en) + d(4, en)) + c(4, qn)  #200 (line in Coconut source)
    assert invert(line1([c(4, qn), e(4, qn)])) == line1([c(4, qn), note(qn, (Gs, 3))])  #201 (line in Coconut source)
    assert shiftPitches(2, c(4, qn)) == d(4, qn)  #202 (line in Coconut source)
    assert times(2, c(4, qn)) == line([c(4, qn), c(4, qn)])  #203 (line in Coconut source)
    assert scaleDurations(2, tune) == line([c(4, en), d(4, sn), rest(sn), e(4, qn)])  #204 (line in Coconut source)
    assert changeInstrument(Cello, instrument(Flute, c(4, qn))) == instrument(  #205 (line in Coconut source)
        Cello, c(4, qn))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_structure)  #195 (line in Coconut source)


def test_parts() -> None:  #210 (line in Coconut source)
    def heard(music):  #211 (line in Coconut source)
        return [(ev.eTime, ev.ePitch, ev.eDur) for ev in perform(music)]  #211 (line in Coconut source)


    assert heard(cut(dqn, tune)) == [  #213 (line in Coconut source)
        (0, 60, Rational(1, 2)), (Rational(1, 2), 62, Rational(1, 4))]  #214 (line in Coconut source)
    assert heard(cut(Rational(5, 16), tune))[1] == (Rational(1, 2), 62, Rational(1, 8))  #216 (line in Coconut source)
    assert heard(remove(hn, tune)) == [(0, 64, 1),]  #217 (line in Coconut source)
    assert heard(cut(hn, forever(c(4, qn)))) == heard(times(2, c(4, qn)))  #218 (line in Coconut source)
    assert heard(c(3, wn) & forever(e(4, hn))) == [(0, 64, 1), (0, 48, 2), (1, 64, 1)]  #219 (line in Coconut source)
    assert heard(cut(qn, remove(dqn, forever(line1([c(4, qn), d(4, qn)]))))) == [  #220 (line in Coconut source)
        (0, 62, Rational(1, 4)), (Rational(1, 4), 60, Rational(1, 4))]  #221 (line in Coconut source)
    assert dur(forever(tune)) == math.inf  #223 (line in Coconut source)
    assert (isinstance)(raised(lambda: perform(forever(tune))), ValueError)  #224 (line in Coconut source)
    # what's cut and what's removed are all of it
    assert dur(cut(dqn, tune)) + dur(remove(dqn, tune)) == dur(tune)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parts)  #210 (line in Coconut source)


def test_performing() -> None:  #229 (line in Coconut source)
    assert perform(tempo(2, transpose(12, instrument(Flute, c(4, qn))))) == [  #230 (line in Coconut source)
        MEvent(Rational(0), Flute, 72, Rational(1, 4), 127),]  #231 (line in Coconut source)
    assert (  #233 (line in Coconut source)
        [ev.eVol for ev in perform(addVolume(50, c(4, qn)) + addVolume(60, d(4, qn)))]  #234 (line in Coconut source)
        == [50, 60])  #235 (line in Coconut source)
    four = line([c(4, qn), c(4, qn), c(4, qn), c(4, qn)])  #237 (line in Coconut source)

    @_coconut_tco  #239 (line in Coconut source)
    def with_(*attributes):  #239 (line in Coconut source)
        return _coconut_tail_call_of(perform)(phrase(attributes, four))  #239 (line in Coconut source)


    assert [ev.eVol for ev in with_(Dyn(OfStdLoudness(MF)))] == [90,] * 4  #241 (line in Coconut source)
    assert (  #242 (line in Coconut source)
        [ev.eVol for ev in with_(Dyn(Loudness(40)), Dyn(Accent(Rational(3, 2))))]  #243 (line in Coconut source)
        == [60,] * 4)  #244 (line in Coconut source)
    assert [ev.eVol for ev in with_(Dyn(Diminuendo(Rational(1, 2))))] == [  #246 (line in Coconut source)
        127, 111, 95, 79]  #247 (line in Coconut source)
    assert [ev.eDur for ev in with_(Art(Staccato(hn)))] == [Rational(1, 4),] * 4  #249 (line in Coconut source)
    assert [ev.eDur for ev in with_(Art(Slurred(2)))] == [1, 1, 1, Rational(1, 2)]  #250 (line in Coconut source)
    slower = with_(Tmp(Ritardando(Rational(1, 2))))  #251 (line in Coconut source)
    assert slower[0].eTime == 0 and slower[-1].eTime + slower[-1].eDur == 3  #252 (line in Coconut source)
    assert perform1Dur(toMusic1(phrase([Tmp(Ritardando(Rational(1, 2))),], four)))[1] == 3  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_performing)  #229 (line in Coconut source)


def test_deep_music() -> None:  #256 (line in Coconut source)
    # however it's nested
    long = reduce((_coconut.operator.add), [c(4, sn),] * 20000)  #258 (line in Coconut source)
    same = reduce((_coconut.operator.add), [c(4, sn),] * 20000)  #259 (line in Coconut source)
    assert long == same and hash(long) == hash(same) and long != same + rest(1)  #260 (line in Coconut source)
    assert dur(long) == 1250 and dur(line([c(4, sn),] * 20000)) == 1250  #261 (line in Coconut source)
    assert len(perform(long)) == 20000  #262 (line in Coconut source)
    assert dur(cut(100, long.__fmap__(_coconut_partial(trans, 1)))) == 100  #263 (line in Coconut source)
    assert len(show(long)) > 100000  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deep_music)  #256 (line in Coconut source)


def test_writing_midi(tmp_path) -> None:  #267 (line in Coconut source)
    path = str(tmp_path / "tune.mid")  #268 (line in Coconut source)
    unIO(writeMidi(path, instrument(Flute, tune)))  #269 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(importFile(path))  #270 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #271 (line in Coconut source)
    if TYPE_CHECKING:  #271 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #271 (line in Coconut source)
        _coconut_match_set_name_midi = _coconut_sentinel  #271 (line in Coconut source)
        midi = _coconut_sentinel  #271 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #271 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #271 (line in Coconut source)
            _coconut_match_set_name_midi = _coconut_match_temp_0[0]  #271 (line in Coconut source)
            _coconut_case_match_check_0 = True  #271 (line in Coconut source)
    if _coconut_case_match_check_0:  #271 (line in Coconut source)
        midi = _coconut_match_set_name_midi  #271 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #271 (line in Coconut source)
        assert toAbsTime(midi.tracks[0]) == [  #272 (line in Coconut source)
            (0, ProgramChange(4, 73)), (0, TempoChange(500000)),  #273 (line in Coconut source)
            (0, NoteOn(4, 60, 127)), (96, NoteOff(4, 60, 127)),  #274 (line in Coconut source)
            (96, NoteOn(4, 62, 127)), (144, NoteOff(4, 62, 127)),  #275 (line in Coconut source)
            (192, NoteOn(4, 64, 127)), (384, NoteOff(4, 64, 127)), (480, TrackEnd())]  #276 (line in Coconut source)
        assert perform(fromMidi(midi)) == perform(instrument(Flute, tune))  #278 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #279 (line in Coconut source)
        if TYPE_CHECKING:  #279 (line in Coconut source)
            other = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #279 (line in Coconut source)
            try: assert not _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right)  #279 (line in Coconut source)
            finally: pass  #279 (line in Coconut source)
        other = _coconut_case_match_to_0  #279 (line in Coconut source)
        assert False, other  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_writing_midi)  #267 (line in Coconut source)


def test_reading_midi() -> None:  #283 (line in Coconut source)
    beat = times(4, perc(BassDrum1, en) + rest(en))  #284 (line in Coconut source)
    song = (  #285 (line in Coconut source)
        instrument(Cello, tune)  #286 (line in Coconut source)
        | beat  #287 (line in Coconut source)
        | instrument(CustomInstrument("Violin (first)"), g(5, wn)))  #288 (line in Coconut source)
    midi = toMidi(perform(song))  #290 (line in Coconut source)
    assert midi.fileType == MultiTrack()  #291 (line in Coconut source)
    assert (  #292 (line in Coconut source)
        {m.channel for track in midi.tracks for _, m in track if (isinstance)(m, NoteOn)}  #293 (line in Coconut source)
        == {0, 1, 9})  #294 (line in Coconut source)
    key = lambda ev: (ev.eTime, ev.ePitch)  #296 (line in Coconut source)
    back = sorted(perform(fromMidi(midi)), key=key)  #297 (line in Coconut source)
    assert [(ev.eTime, ev.ePitch, ev.eDur) for ev in back] == [  #298 (line in Coconut source)
        (ev.eTime, ev.ePitch, ev.eDur) for ev in sorted(perform(song), key=key)]  #299 (line in Coconut source)
    assert {ev.eInst for ev in back} == {Cello, Percussion, Violin}  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reading_midi)  #283 (line in Coconut source)


def test_tempo_changes() -> None:  #304 (line in Coconut source)
    from prelude.Codec.Midi import Midi  #305 (line in Coconut source)
    from prelude.Codec.Midi import SingleTrack  #305 (line in Coconut source)
    from prelude.Codec.Midi import TicksPerBeat  #305 (line in Coconut source)

    midi = Midi(SingleTrack(), TicksPerBeat(1), [[  #307 (line in Coconut source)
        (0, NoteOn(0, 60, 1)), (1, NoteOn(0, 60, 0)),  #308 (line in Coconut source)
        (0, TempoChange(1000000)), (0, NoteOn(0, 62, 1)), (2, NoteOff(0, 62, 1)),  #309 (line in Coconut source)
        (0, TempoChange(250000)), (0, NoteOn(0, 64, 1)), (4, TrackEnd())],])  #310 (line in Coconut source)
    assert [(ev.eTime, ev.eDur) for ev in perform(fromMidi(midi))] == [  #312 (line in Coconut source)
        (0, Rational(1, 2)), (Rational(1, 2), 2), (Rational(5, 2), 1)]  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tempo_changes)  #304 (line in Coconut source)


def test_restructuring() -> None:  #317 (line in Coconut source)
    # melodies and chords, from notes that are only at once
    notes = chord(  #319 (line in Coconut source)
        [offset(hn, e(4, hn)), c(4, qn), offset(qn, d(4, qn)), offset(hn, g(4, hn))])  #320 (line in Coconut source)
    assert restructure(notes) == chord([  #322 (line in Coconut source)
        instrument(AcousticGrandPiano, line1([  #323 (line in Coconut source)
            addVolume(127, c(4, qn)),  #324 (line in Coconut source)
            addVolume(127, d(4, qn)),  #325 (line in Coconut source)
            addVolume(127, e(4, hn) | g(4, hn))])),])  #326 (line in Coconut source)
    assert perform(restructure(tune)) == perform(tune)  #329 (line in Coconut source)


# Sound:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_restructuring)  #317 (line in Coconut source)


def taken(sf, n, xs=None, rate=1000.0):  #335 (line in Coconut source)
    return list(  #335 (line in Coconut source)
        _coconut_iter_getitem(sf.run(rate, iter((itertools.repeat(()) if xs is None else xs))), _coconut.slice(None, n)))  #336 (line in Coconut source)



def test_signals() -> None:  #340 (line in Coconut source)
    assert taken(countUp, 3) == [0, 1, 2] and taken(countDown(3), 2) == [3, 2]  #341 (line in Coconut source)
    assert taken(integral, 3, [1000, 2000, 3000]) == [0, 1, 3]  #342 (line in Coconut source)
    assert taken(delay(0), 3, [1, 2, 3]) == [0, 1, 2]  #343 (line in Coconut source)
    assert taken(1 - countUp * 2, 3) == [1, -1, -3]  #344 (line in Coconut source)
    assert taken(countUp + countUp.__fmap__((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))), 3) == [0, 11, 22]  #345 (line in Coconut source)
    assert taken(andThen(countUp, delay(7)), 3) == [7, 0, 1]  #346 (line in Coconut source)

    def added(pair: (_coconut.typing.Tuple[int, int])) -> (_coconut.typing.Tuple[int, int]):  #348 (line in Coconut source)
        return (sum(pair), sum(pair))  #348 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(added, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #348 (line in Coconut source)


    assert taken(loopPre(0, SigFun.__arr__(added)), 4, [1, 2, 3, 4]) == [1, 3, 6, 10]  #350 (line in Coconut source)
    assert taken(upsample(countUp, 250.0), 9) == [0,] * 4 + [1,] * 4 + [2,]  #351 (line in Coconut source)
    assert (isinstance)(raised(lambda: taken(upsample(countUp, 2000.0), 1)), ValueError)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_signals)  #340 (line in Coconut source)


def test_proc() -> None:  #355 (line in Coconut source)
    @proc  #356 (line in Coconut source)
    async def together(x: int) -> (_coconut.typing.Tuple[int, int, float]):  #357 (line in Coconut source)
        before = await delay(0)(x)  #358 (line in Coconut source)
        total = await integral(before)  #359 (line in Coconut source)
        return (x, before, total)  #360 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(together, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "float": lambda: float})  #356 (line in Coconut source)


    assert taken(together, 3, [1000, 2000, 3000]) == [  #362 (line in Coconut source)
        (1000, 0, 0), (2000, 1000, 0), (3000, 2000, 1)]  #363 (line in Coconut source)
    # what needs only part of its input so far gives the same as when it's run by itself
    filters = [  #366 (line in Coconut source)
        osc(tableSines(64, [1,]), 0.25),  #367 (line in Coconut source)
        oscI(tableSines(64, [1,]), 0),  #368 (line in Coconut source)
        noiseBLI(1),  #369 (line in Coconut source)
        noiseBLH(1),  #370 (line in Coconut source)
        delayLine(0.003),  #371 (line in Coconut source)
        delayLineT(4, tableLinear(4, 0, [(1, 1),])), upsample(integral, 100.0)]  #372 (line in Coconut source)
    xs = [50 + 10 * i for i in range(40)]  #374 (line in Coconut source)

    _coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #376 (line in Coconut source)

    def by_moments(sf: SigFun[float, _coconut_typevar_X_0]) -> SigFun[float, _coconut_typevar_X_0]:  #376 (line in Coconut source)
        @proc  #377 (line in Coconut source)
        async def moment(x: float) -> _coconut_typevar_X_0:  #378 (line in Coconut source)
            return await sf(x)  #379 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(moment, None, lambda: {"float": lambda: float, "_coconut_typevar_X_0": lambda: _coconut_typevar_X_0})  #377 (line in Coconut source)


        return moment  #381 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(by_moments, None, lambda: {"SigFun": lambda: SigFun, "float": lambda: float, "_coconut_typevar_X_0": lambda: _coconut_typevar_X_0})  #376 (line in Coconut source)


    assert [taken(by_moments(sf), 40, xs) for sf in filters] == [  #383 (line in Coconut source)
        taken(sf, 40, xs) for sf in filters]  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_proc)  #355 (line in Coconut source)


def test_tables() -> None:  #388 (line in Coconut source)
    assert tableLinear(4, 0, [(0.5, 1), (0.5, 0)]).samples == [0, 0.5, 1, 0.5, 0]  #389 (line in Coconut source)
    assert tableLinearN(4, 0, [(1, 4), (1, 0)]).samples == [0, 0.5, 1, 0.5, 0]  #390 (line in Coconut source)
    assert tableSines(4, [2,]).samples == pytest.approx([0, 2, 0, -2, 0])  #391 (line in Coconut source)
    assert tableSinesN(4, [2,]).samples == pytest.approx([0, 1, 0, -1, 0])  #392 (line in Coconut source)
    assert tableSines3(4, [(1, 1, 90),]).samples == pytest.approx([1, 0, -1, 0, 1])  #393 (line in Coconut source)
    expon = tableExpon(4, 1, [(1, 2),]).samples  #394 (line in Coconut source)
    assert expon[0] == 1 and expon[2] == pytest.approx(  #395 (line in Coconut source)
        1 + (math.exp(0.5) - 1) / (math.e - 1))  #396 (line in Coconut source)
    assert tableBessel(4, 3).samples[0] == 0  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tables)  #388 (line in Coconut source)


def loudness(sf, freq, rate=8000.0) -> float:  #401 (line in Coconut source)
    """How much of a frequency there is in a second of a signal, after it has settled."""  #402 (line in Coconut source)
    xs = taken(sf, 8000, rate=rate)[4000:]  #403 (line in Coconut source)
    return (  #404 (line in Coconut source)
        2  #405 (line in Coconut source)
        * abs(  #406 (line in Coconut source)
            sum((x * cmath.exp(-2j * math.pi * freq * i / rate) for i, x in enumerate(xs))))  #407 (line in Coconut source)
        / len(xs))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loudness)  #401 (line in Coconut source)


def test_oscillators() -> None:  #413 (line in Coconut source)
    sine = tableSinesN(4096, [1,])  #414 (line in Coconut source)
    assert taken(oscFixed(100), 8) == pytest.approx(  #415 (line in Coconut source)
        [math.sin(2 * math.pi * 0.1 * (i + 2)) for i in range(8)])  #416 (line in Coconut source)
    assert loudness(andThen(constA(440), osc(sine, 0)), 440) == pytest.approx(  #418 (line in Coconut source)
        1, abs=0.01)  #419 (line in Coconut source)
    assert (  #421 (line in Coconut source)
        loudness(andThen(constA((200, 2)), oscPartials(sine, 0)), 400)  #422 (line in Coconut source)
        == pytest.approx(0.5, abs=0.01))  #423 (line in Coconut source)
    assert taken(oscDur(tableLinear(4, 0, [(1, 1),]), 0.002, 0.004), 8) == [  #425 (line in Coconut source)
        0, 0, 0, 0.25, 0.5, 0.75, 0.75, 0.75]  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_oscillators)  #413 (line in Coconut source)


def test_filters() -> None:  #430 (line in Coconut source)
    def filtered(sf, *settings):  #431 (line in Coconut source)
        return [loudness(oscFixed(freq).__fmap__(lambda x: (x, *settings)).__andThen__(sf), freq)  #432 (line in Coconut source)
            for freq in (100, 1000, 3000)]  #433 (line in Coconut source)


    low, _, high = filtered(filterLowPass, 500)  #436 (line in Coconut source)
    assert low > 0.9 and high < 0.3  #437 (line in Coconut source)
    low2, _, high2 = filtered(filterHighPass, 500)  #438 (line in Coconut source)
    assert low2 < 0.3 and high2 > 0.7  #439 (line in Coconut source)
    low3, mid3, high3 = filtered(filterBandPass(1), 1000, 100)  #440 (line in Coconut source)
    assert mid3 == pytest.approx(1, abs=0.05) and low3 < 0.1 and high3 < 0.1  #441 (line in Coconut source)
    low4, _, high4 = filtered(filterLowPassBW, 1000)  #442 (line in Coconut source)
    assert low4 == pytest.approx(1, abs=0.01) and high4 < 0.05  #443 (line in Coconut source)
    low5, _, high5 = filtered(filterHighPassBW, 1000)  #444 (line in Coconut source)
    assert low5 < 0.05 and high5 == pytest.approx(1, abs=0.05)  #445 (line in Coconut source)
    low6, mid6, high6 = filtered(filterBandPassBW, 1000, 100)  #446 (line in Coconut source)
    assert low6 < 0.1 and mid6 == pytest.approx(1, abs=0.01) and high6 < 0.1  #447 (line in Coconut source)
    low7, mid7, high7 = filtered(filterBandStopBW, 1000, 100)  #448 (line in Coconut source)
    assert low7 > 0.95 and mid7 < 0.01 and high7 > 0.95  #449 (line in Coconut source)
    assert taken(filterComb(0.002), 7, [(1, 1),] + [(0, 1),] * 9)[3] == 1  #450 (line in Coconut source)
    balanced = oscFixed(100).__fmap__(lambda x: (x * 0.1, x)).__andThen__(balance(10))  #451 (line in Coconut source)
    assert loudness(balanced, 100) == pytest.approx(1, abs=0.05)  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filters)  #430 (line in Coconut source)


def test_delays() -> None:  #455 (line in Coconut source)
    assert taken(delayLine(0.002), 5, [1, 2, 3, 4, 5]) == [0, 0, 0, 1, 2]  #456 (line in Coconut source)
    assert (  #457 (line in Coconut source)
        taken(delayLine1(0.003), 5, [(1, 0), (2, 0), (3, 0.001), (4, 0.001), (5, 0.003)])  #458 (line in Coconut source)
        == [0, 1, 1, 2, 1])  #459 (line in Coconut source)
    string = taken(pluck(tableSinesN(256, [1,] * 16), 10, SimpleAveraging()), 2000)  #461 (line in Coconut source)
    assert max(map(abs, string[:100])) > 0.95 and 0 < max(map(abs, string[-100:])) < 0.9  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_delays)  #455 (line in Coconut source)


def test_noise() -> None:  #465 (line in Coconut source)
    noise = taken(noiseWhite(42), 5000)  #466 (line in Coconut source)
    assert noise == taken(noiseWhite(42), 5000) and noise != taken(noiseWhite(43), 5000)  #467 (line in Coconut source)
    assert -1 <= min(noise) < -0.9 and 0.9 < max(noise) <= 1 and abs(sum(noise)) < 200  #468 (line in Coconut source)
    held = taken(noiseBLH(1), 20, itertools.repeat(100))  #469 (line in Coconut source)
    assert len(set(held[:10])) == 1 and held[9] != held[10]  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_noise)  #465 (line in Coconut source)


def test_envelopes() -> None:  #473 (line in Coconut source)
    assert taken(envLine(0, 0.01, 1), 3) == pytest.approx([0, 0.1, 0.2])  #474 (line in Coconut source)
    assert taken(envExpon(1, 0.002, 4), 3) == pytest.approx([1, 2, 4])  #475 (line in Coconut source)
    assert taken(envASR(0.002, 0.006, 0.002), 8) == pytest.approx(  #476 (line in Coconut source)
        [0, 0.5, 1, 1, 1, 0.5, 0, 0])  #477 (line in Coconut source)
    assert taken(envExponSeg([1, 4, 1], [0.002, 0.001]), 5) == pytest.approx(  #479 (line in Coconut source)
        [1, 2, 4, 1, 1])  #480 (line in Coconut source)
    shaped = taken(  #482 (line in Coconut source)
        envCSEnvlpx(0.01, 0.1, 0.01, tableLinear(64, 0, [(1, 1),]), 0.5, 0.01), 100)  #483 (line in Coconut source)
    assert (  #485 (line in Coconut source)
        shaped[0] == 0  #486 (line in Coconut source)
        and 0.8 < max(shaped) < 1  #487 (line in Coconut source)
        and shaped[89] == pytest.approx(max(shaped) / 2, abs=0.02))  #488 (line in Coconut source)
    assert shaped[99] == pytest.approx(shaped[89] / 100, rel=0.05)  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_envelopes)  #473 (line in Coconut source)


def test_events() -> None:  #493 (line in Coconut source)
    assert (  #494 (line in Coconut source)
        [i for i, ev in enumerate(taken(milliseconds, 10, rate=4000.0)) if ev != nothing]  #495 (line in Coconut source)
        == [0, 4, 8])  #496 (line in Coconut source)
    assert (  #498 (line in Coconut source)
        [i for i, ev in enumerate(taken(countTime(2, samples), 7)) if ev != nothing]  #499 (line in Coconut source)
        == [2, 4, 6])  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_events)  #493 (line in Coconut source)


def test_rendering(tmp_path) -> None:  #504 (line in Coconut source)
    def beep(_d, n, volume, _):  #505 (line in Coconut source)
        return oscFixed(apToHz(n)) * (volume / 127) * constA(1)  #505 (line in Coconut source)


    seconds_, sound = renderSF(  #507 (line in Coconut source)
        times(2, a(4, en)) | offset(qn, addVolume(127, a(5, en)).__fmap__(_coconut.operator.itemgetter((0)))),  #508 (line in Coconut source)
        [(AcousticGrandPiano, beep),])  #509 (line in Coconut source)
    assert seconds_ == 0.75, TYPE_CHECKING or _coconut_assert_msg('seconds_ == 0.75', 'seconds_', seconds_)  #511 (line in Coconut source)
    xs = taken(sound, 8000, rate=8000.0)  #512 (line in Coconut source)
    assert xs[:2000] == taken(oscFixed(440), 2000, rate=8000.0)  #513 (line in Coconut source)
    # (the second note starts again)
    assert xs[2000:4000] == xs[:2000] and xs[4000:6000] == taken(  #515 (line in Coconut source)
        oscFixed(880), 2000, rate=8000.0)  #516 (line in Coconut source)
    assert set(xs[6000:]) == {0}  #518 (line in Coconut source)
    assert (  #519 (line in Coconut source)
        (isinstance)(  #521 (line in Coconut source)
        raised(lambda: renderSF(instrument(Flute, a(4, en)), [(AcousticGrandPiano, beep),])),  #520 (line in Coconut source)
        ValueError))  #521 (line in Coconut source)

    path = str(tmp_path / "a.wav")  #524 (line in Coconut source)
    stereo = lift(_coconut_comma_op)(lambda x: x, lambda x: -3 * x)  #525 (line in Coconut source)
    unIO(outFileNorm(path, 0.1, oscFixed(440).__fmap__(stereo), 8000.0))  #526 (line in Coconut source)
    _coconut_case_match_to_1 = unIO(Wav.importFile(Int32, path))  #527 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #528 (line in Coconut source)
    if TYPE_CHECKING:  #528 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #528 (line in Coconut source)
        _coconut_match_set_name_audio = _coconut_sentinel  #528 (line in Coconut source)
        audio = _coconut_sentinel  #528 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right):  #528 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #528 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #528 (line in Coconut source)
            _coconut_match_set_name_audio = _coconut_match_temp_1[0]  #528 (line in Coconut source)
            _coconut_case_match_check_1 = True  #528 (line in Coconut source)
    if _coconut_case_match_check_1:  #528 (line in Coconut source)
        audio = _coconut_match_set_name_audio  #528 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #528 (line in Coconut source)
        assert (audio.sampleRate, audio.channelNumber, len(audio.sampleData)) == (  #529 (line in Coconut source)
            8000, 2, 1600)  #530 (line in Coconut source)
        loudest = max(audio.sampleData) / 2**31  #532 (line in Coconut source)
        assert loudest == pytest.approx(0.999, abs=0.001)  #533 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #534 (line in Coconut source)
        if TYPE_CHECKING:  #534 (line in Coconut source)
            other = _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #534 (line in Coconut source)
            try: assert not _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right)  #534 (line in Coconut source)
            finally: pass  #534 (line in Coconut source)
        other = _coconut_case_match_to_1  #534 (line in Coconut source)
        assert False, other  #535 (line in Coconut source)
    assert maxSample(0.1, oscFixed(440) * 2, 8000.0) == pytest.approx(2, abs=0.01)  #536 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rendering)  #504 (line in Coconut source)
