#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb64d1c09

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/RIO/Prelude/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
RIO.Prelude: what RIO adds to Haskell's Prelude (see prelude.RIO).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



from prelude.RIO.Internal import RIO  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.RIO.Internal import asRIO  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.RIO.Internal import rio  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.RIO.Internal import runRIO  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.RIO.Internal import liftRIO  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.RIO.Internal import mapRIO  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.RIO.Internal import view  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.RIO.Internal import has  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.RIO.Internal import SomeRef  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.RIO.Internal import newSomeRef  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.RIO.Internal import newUnboxedSomeRef  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.RIO.Internal import readSomeRef  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.RIO.Internal import writeSomeRef  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.RIO.Internal import modifySomeRef  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.RIO.Internal import stateRefL  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.RIO.Internal import writeRefL  # NOQA (re-exported)  #5 (line in Coconut source)
from prelude.RIO.Prelude.Display import display  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.RIO.Prelude.Display import textDisplay  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.RIO.Prelude.Display import displayShow  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.RIO.Prelude.Display import displayBytesUtf8  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.RIO.Prelude.Display import utf8BuilderToText  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.RIO.Prelude.Display import utf8BuilderToLazyText  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.RIO.Prelude.Display import writeFileUtf8Builder  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.RIO.Prelude.Display import Utf8Builder  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.RIO.Prelude.Extra import mapMaybeA  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.RIO.Prelude.Extra import fromFirst  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.RIO.Prelude.Extra import forMaybeA  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.RIO.Prelude.Extra import forMaybeM  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.RIO.Prelude.Extra import foldMapM  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.RIO.Prelude.IO import readFileBinary  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.RIO.Prelude.IO import writeFileBinary  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.RIO.Prelude.IO import hPutBuilder  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.RIO.Prelude.IO import readFileUtf8  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.RIO.Prelude.IO import writeFileUtf8  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.RIO.Prelude.IO import withLazyFile  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.RIO.Prelude.IO import withLazyFileUtf8  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LevelDebug  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LevelError  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LevelInfo  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LevelOther  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LevelWarn  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LogLevel  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LogSource  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import CallStack  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LogColors  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LogOptions  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logOptionsMemory  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logOptionsHandle  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogMinLevel  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogMinLevelIO  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogVerboseFormat  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogVerboseFormatIO  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogTerminal  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogUseTime  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogUseColor  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogUseLoc  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogFormat  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogLevelColors  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogSecondaryColor  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogAccentColors  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LogFunc  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import mkLogFunc  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logFuncL  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import displayCallStack  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import newLogFunc  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import withLogFunc  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logGeneric  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logDebug  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logInfo  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logWarn  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logError  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logOther  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logDebugS  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logInfoS  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logWarnS  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logErrorS  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logOtherS  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logSticky  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logStickyDone  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import noLogging  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logFuncUseColorL  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logFuncLogLevelColorsL  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logFuncSecondaryColorL  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logFuncAccentColorsL  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import GLogFunc  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import mkGLogFunc  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import contramapGLogFunc  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import contramapMaybeGLogFunc  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import gLogFuncL  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import glog  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import getLogLevel  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import getLogSource  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import gLogFuncClassic  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.RIO.Prelude.Simple import SimpleApp  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.RIO.Prelude.Simple import mkSimpleApp  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.RIO.Prelude.Simple import runSimpleApp  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceIO  # NOQA (re-exported)  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceEventIO  # NOQA (re-exported)  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceMarkerIO  # NOQA (re-exported)  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceShowIO  # NOQA (re-exported)  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceShowEventIO  # NOQA (re-exported)  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceShowMarkerIO  # NOQA (re-exported)  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceDisplayIO  # NOQA (re-exported)  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceDisplayM  # NOQA (re-exported)  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceDisplayEventIO  # NOQA (re-exported)  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceDisplayMarkerIO  # NOQA (re-exported)  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceShowEvent  # NOQA (re-exported)  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceShowMarker  # NOQA (re-exported)  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceShowStack  # NOQA (re-exported)  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceDisplay  # NOQA (re-exported)  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceDisplayId  # NOQA (re-exported)  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceDisplayEvent  # NOQA (re-exported)  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceDisplayMarker  # NOQA (re-exported)  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceDisplayStack  # NOQA (re-exported)  #113 (line in Coconut source)
from prelude.RIO.Prelude.URef import URef  # NOQA (re-exported)  #133 (line in Coconut source)
from prelude.RIO.Prelude.URef import IOURef  # NOQA (re-exported)  #133 (line in Coconut source)
from prelude.RIO.Prelude.URef import newURef  # NOQA (re-exported)  #133 (line in Coconut source)
from prelude.RIO.Prelude.URef import readURef  # NOQA (re-exported)  #133 (line in Coconut source)
from prelude.RIO.Prelude.URef import writeURef  # NOQA (re-exported)  #133 (line in Coconut source)
from prelude.RIO.Prelude.URef import modifyURef  # NOQA (re-exported)  #133 (line in Coconut source)
from prelude import _coconut_op_U3c_U26_U3e  # NOQA (re-exported)  #141 (line in Coconut source)


__all__ = [  #144 (line in Coconut source)
    "LevelDebug",  #145 (line in Coconut source)
    "LevelError",  #146 (line in Coconut source)
    "LevelInfo",  #147 (line in Coconut source)
    "LevelOther",  #148 (line in Coconut source)
    "LevelWarn",  #149 (line in Coconut source)
    "LogLevel",  #150 (line in Coconut source)
    "LogSource",  #151 (line in Coconut source)
    "CallStack", "_coconut_op_U3c_U26_U3e",  #152 (line in Coconut source)
    "RIO",  #154 (line in Coconut source)
    "asRIO",  #155 (line in Coconut source)
    "rio",  #156 (line in Coconut source)
    "runRIO",  #157 (line in Coconut source)
    "liftRIO",  #158 (line in Coconut source)
    "mapRIO",  #159 (line in Coconut source)
    "view",  #160 (line in Coconut source)
    "has",  #161 (line in Coconut source)
    "SomeRef",  #162 (line in Coconut source)
    "newSomeRef",  #163 (line in Coconut source)
    "newUnboxedSomeRef",  #164 (line in Coconut source)
    "readSomeRef",  #165 (line in Coconut source)
    "writeSomeRef",  #166 (line in Coconut source)
    "modifySomeRef",  #167 (line in Coconut source)
    "stateRefL",  #168 (line in Coconut source)
    "writeRefL",  #169 (line in Coconut source)
    "display",  #170 (line in Coconut source)
    "textDisplay",  #171 (line in Coconut source)
    "displayShow",  #172 (line in Coconut source)
    "displayBytesUtf8",  #173 (line in Coconut source)
    "utf8BuilderToText",  #174 (line in Coconut source)
    "utf8BuilderToLazyText",  #175 (line in Coconut source)
    "writeFileUtf8Builder",  #176 (line in Coconut source)
    "Utf8Builder",  #177 (line in Coconut source)
    "mapMaybeA",  #178 (line in Coconut source)
    "fromFirst",  #179 (line in Coconut source)
    "forMaybeA",  #180 (line in Coconut source)
    "forMaybeM",  #181 (line in Coconut source)
    "foldMapM",  #182 (line in Coconut source)
    "readFileBinary",  #183 (line in Coconut source)
    "writeFileBinary",  #184 (line in Coconut source)
    "hPutBuilder",  #185 (line in Coconut source)
    "readFileUtf8",  #186 (line in Coconut source)
    "writeFileUtf8",  #187 (line in Coconut source)
    "withLazyFile",  #188 (line in Coconut source)
    "withLazyFileUtf8",  #189 (line in Coconut source)
    "LogColors",  #190 (line in Coconut source)
    "LogOptions",  #191 (line in Coconut source)
    "logOptionsMemory",  #192 (line in Coconut source)
    "logOptionsHandle",  #193 (line in Coconut source)
    "setLogMinLevel",  #194 (line in Coconut source)
    "setLogMinLevelIO",  #195 (line in Coconut source)
    "setLogVerboseFormat",  #196 (line in Coconut source)
    "setLogVerboseFormatIO",  #197 (line in Coconut source)
    "setLogTerminal",  #198 (line in Coconut source)
    "setLogUseTime",  #199 (line in Coconut source)
    "setLogUseColor",  #200 (line in Coconut source)
    "setLogUseLoc",  #201 (line in Coconut source)
    "setLogFormat",  #202 (line in Coconut source)
    "setLogLevelColors",  #203 (line in Coconut source)
    "setLogSecondaryColor",  #204 (line in Coconut source)
    "setLogAccentColors",  #205 (line in Coconut source)
    "LogFunc",  #206 (line in Coconut source)
    "mkLogFunc",  #207 (line in Coconut source)
    "logFuncL",  #208 (line in Coconut source)
    "displayCallStack",  #209 (line in Coconut source)
    "newLogFunc",  #210 (line in Coconut source)
    "withLogFunc",  #211 (line in Coconut source)
    "logGeneric",  #212 (line in Coconut source)
    "logDebug",  #213 (line in Coconut source)
    "logInfo",  #214 (line in Coconut source)
    "logWarn",  #215 (line in Coconut source)
    "logError",  #216 (line in Coconut source)
    "logOther",  #217 (line in Coconut source)
    "logDebugS",  #218 (line in Coconut source)
    "logInfoS",  #219 (line in Coconut source)
    "logWarnS",  #220 (line in Coconut source)
    "logErrorS",  #221 (line in Coconut source)
    "logOtherS",  #222 (line in Coconut source)
    "logSticky",  #223 (line in Coconut source)
    "logStickyDone",  #224 (line in Coconut source)
    "noLogging",  #225 (line in Coconut source)
    "logFuncUseColorL",  #226 (line in Coconut source)
    "logFuncLogLevelColorsL",  #227 (line in Coconut source)
    "logFuncSecondaryColorL",  #228 (line in Coconut source)
    "logFuncAccentColorsL",  #229 (line in Coconut source)
    "GLogFunc",  #230 (line in Coconut source)
    "mkGLogFunc",  #231 (line in Coconut source)
    "contramapGLogFunc",  #232 (line in Coconut source)
    "contramapMaybeGLogFunc",  #233 (line in Coconut source)
    "gLogFuncL",  #234 (line in Coconut source)
    "glog",  #235 (line in Coconut source)
    "getLogLevel",  #236 (line in Coconut source)
    "getLogSource",  #237 (line in Coconut source)
    "gLogFuncClassic",  #238 (line in Coconut source)
    "SimpleApp",  #239 (line in Coconut source)
    "mkSimpleApp",  #240 (line in Coconut source)
    "runSimpleApp",  #241 (line in Coconut source)
    "traceIO",  #242 (line in Coconut source)
    "traceEventIO",  #243 (line in Coconut source)
    "traceMarkerIO",  #244 (line in Coconut source)
    "traceShowIO",  #245 (line in Coconut source)
    "traceShowEventIO",  #246 (line in Coconut source)
    "traceShowMarkerIO",  #247 (line in Coconut source)
    "traceDisplayIO",  #248 (line in Coconut source)
    "traceDisplayM",  #249 (line in Coconut source)
    "traceDisplayEventIO",  #250 (line in Coconut source)
    "traceDisplayMarkerIO",  #251 (line in Coconut source)
    "traceShowEvent",  #252 (line in Coconut source)
    "traceShowMarker",  #253 (line in Coconut source)
    "traceShowStack",  #254 (line in Coconut source)
    "traceDisplay",  #255 (line in Coconut source)
    "traceDisplayId",  #256 (line in Coconut source)
    "traceDisplayEvent",  #257 (line in Coconut source)
    "traceDisplayMarker",  #258 (line in Coconut source)
    "traceDisplayStack",  #259 (line in Coconut source)
    "URef",  #260 (line in Coconut source)
    "IOURef",  #261 (line in Coconut source)
    "newURef",  #262 (line in Coconut source)
    "readURef",  #263 (line in Coconut source)
    "writeURef",  #264 (line in Coconut source)
    "modifyURef"]  #265 (line in Coconut source)
