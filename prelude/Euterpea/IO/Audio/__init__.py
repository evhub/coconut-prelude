#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa578c2fe

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Euterpea/IO/Audio/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Euterpea.IO.Audio (the Euterpea package): sound, as signal functions."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



from prelude.Euterpea.IO.Audio.Types import AudRate  # NOQA (re-exported)  #3 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import CtrRate  # NOQA (re-exported)  #3 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import SigFun  # NOQA (re-exported)  #3 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import AudSF  # NOQA (re-exported)  #3 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import CtrSF  # NOQA (re-exported)  #3 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import Signal  # NOQA (re-exported)  #3 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import Mono  # NOQA (re-exported)  #3 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import Stereo  # NOQA (re-exported)  #3 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import source  # NOQA (re-exported)  #3 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import stateful  # NOQA (re-exported)  #3 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import delayed  # NOQA (re-exported)  #3 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import delay  # NOQA (re-exported)  #3 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import loopPre  # NOQA (re-exported)  #3 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import proc  # NOQA (re-exported)  #3 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import mix  # NOQA (re-exported)  #3 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import collapse  # NOQA (re-exported)  #3 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Types import numChans  # NOQA (re-exported)  #3 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Basics import outA  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Basics import integral  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Basics import countDown  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Basics import countUp  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Basics import upsample  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Basics import apToHz  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Basics import pchToHz  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import constA  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import Table  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import funToTable  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import tableLinear  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import tableLinearN  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import tableExpon  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import tableExponN  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import tableSines3  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import tableSines3N  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import tableSines  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import tableSinesN  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import tableBessel  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import tableBesselN  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import osc  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import oscI  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import oscFixed  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import oscDur  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import oscDurI  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import oscPartials  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import PluckDecayMethod  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import SimpleAveraging  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import WeightedAveraging  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import pluck  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import delayLine  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import delayLineT  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import delayLine1  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import noiseWhite  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import noiseBLI  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import noiseBLH  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import balance  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import filterLowPass  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import filterHighPass  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import filterBandPass  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import filterBandStop  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import filterLowPassBW  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import filterHighPassBW  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import filterBandPassBW  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import filterBandStopBW  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import filterComb  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import envLine  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import envExpon  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import envLineSeg  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import envExponSeg  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import envASR  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import envCSEnvlpx  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import samples  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import milliseconds  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import seconds  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.BasicSigFuns import countTime  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Render import Instr  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Render import InstrMap  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Euterpea.IO.Audio.Render import renderSF  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Euterpea.IO.Audio.IO import toSamples  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Euterpea.IO.Audio.IO import maxSample  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Euterpea.IO.Audio.IO import outFile  # NOQA (re-exported)  #87 (line in Coconut source)
from prelude.Euterpea.IO.Audio.IO import outFileNorm  # NOQA (re-exported)  #87 (line in Coconut source)


__all__ = [  #95 (line in Coconut source)
    "AudRate",  #96 (line in Coconut source)
    "CtrRate",  #97 (line in Coconut source)
    "SigFun",  #98 (line in Coconut source)
    "AudSF",  #99 (line in Coconut source)
    "CtrSF",  #100 (line in Coconut source)
    "Signal",  #101 (line in Coconut source)
    "Mono",  #102 (line in Coconut source)
    "Stereo",  #103 (line in Coconut source)
    "source",  #104 (line in Coconut source)
    "stateful",  #105 (line in Coconut source)
    "delayed",  #106 (line in Coconut source)
    "delay",  #107 (line in Coconut source)
    "loopPre",  #108 (line in Coconut source)
    "proc",  #109 (line in Coconut source)
    "mix",  #110 (line in Coconut source)
    "collapse",  #111 (line in Coconut source)
    "numChans",  #112 (line in Coconut source)
    "outA",  #113 (line in Coconut source)
    "integral",  #114 (line in Coconut source)
    "countDown",  #115 (line in Coconut source)
    "countUp",  #116 (line in Coconut source)
    "upsample",  #117 (line in Coconut source)
    "apToHz",  #118 (line in Coconut source)
    "pchToHz",  #119 (line in Coconut source)
    "constA",  #120 (line in Coconut source)
    "Table",  #121 (line in Coconut source)
    "funToTable",  #122 (line in Coconut source)
    "tableLinear",  #123 (line in Coconut source)
    "tableLinearN",  #124 (line in Coconut source)
    "tableExpon",  #125 (line in Coconut source)
    "tableExponN",  #126 (line in Coconut source)
    "tableSines3",  #127 (line in Coconut source)
    "tableSines3N",  #128 (line in Coconut source)
    "tableSines",  #129 (line in Coconut source)
    "tableSinesN",  #130 (line in Coconut source)
    "tableBessel",  #131 (line in Coconut source)
    "tableBesselN",  #132 (line in Coconut source)
    "osc",  #133 (line in Coconut source)
    "oscI",  #134 (line in Coconut source)
    "oscFixed",  #135 (line in Coconut source)
    "oscDur",  #136 (line in Coconut source)
    "oscDurI",  #137 (line in Coconut source)
    "oscPartials",  #138 (line in Coconut source)
    "PluckDecayMethod",  #139 (line in Coconut source)
    "SimpleAveraging",  #140 (line in Coconut source)
    "WeightedAveraging",  #141 (line in Coconut source)
    "pluck",  #142 (line in Coconut source)
    "delayLine",  #143 (line in Coconut source)
    "delayLineT",  #144 (line in Coconut source)
    "delayLine1",  #145 (line in Coconut source)
    "noiseWhite",  #146 (line in Coconut source)
    "noiseBLI",  #147 (line in Coconut source)
    "noiseBLH",  #148 (line in Coconut source)
    "balance",  #149 (line in Coconut source)
    "filterLowPass",  #150 (line in Coconut source)
    "filterHighPass",  #151 (line in Coconut source)
    "filterBandPass",  #152 (line in Coconut source)
    "filterBandStop",  #153 (line in Coconut source)
    "filterLowPassBW",  #154 (line in Coconut source)
    "filterHighPassBW",  #155 (line in Coconut source)
    "filterBandPassBW",  #156 (line in Coconut source)
    "filterBandStopBW",  #157 (line in Coconut source)
    "filterComb",  #158 (line in Coconut source)
    "envLine",  #159 (line in Coconut source)
    "envExpon",  #160 (line in Coconut source)
    "envLineSeg",  #161 (line in Coconut source)
    "envExponSeg",  #162 (line in Coconut source)
    "envASR",  #163 (line in Coconut source)
    "envCSEnvlpx",  #164 (line in Coconut source)
    "samples",  #165 (line in Coconut source)
    "milliseconds",  #166 (line in Coconut source)
    "seconds",  #167 (line in Coconut source)
    "countTime",  #168 (line in Coconut source)
    "Instr",  #169 (line in Coconut source)
    "InstrMap",  #170 (line in Coconut source)
    "renderSF",  #171 (line in Coconut source)
    "toSamples",  #172 (line in Coconut source)
    "maxSample",  #173 (line in Coconut source)
    "outFile",  #174 (line in Coconut source)
    "outFileNorm"]  #175 (line in Coconut source)
