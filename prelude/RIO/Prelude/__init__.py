#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x79bcbe2b

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from prelude.RIO.Internal import RIO  #5 (line in Coconut source)
from prelude.RIO.Internal import asRIO  #5 (line in Coconut source)
from prelude.RIO.Internal import rio  #5 (line in Coconut source)
from prelude.RIO.Internal import runRIO  #5 (line in Coconut source)
from prelude.RIO.Internal import liftRIO  #5 (line in Coconut source)
from prelude.RIO.Internal import mapRIO  #5 (line in Coconut source)
from prelude.RIO.Internal import view  #5 (line in Coconut source)
from prelude.RIO.Internal import has  #5 (line in Coconut source)
from prelude.RIO.Internal import SomeRef  #5 (line in Coconut source)
from prelude.RIO.Internal import newSomeRef  #5 (line in Coconut source)
from prelude.RIO.Internal import newUnboxedSomeRef  #5 (line in Coconut source)
from prelude.RIO.Internal import readSomeRef  #5 (line in Coconut source)
from prelude.RIO.Internal import writeSomeRef  #5 (line in Coconut source)
from prelude.RIO.Internal import modifySomeRef  #5 (line in Coconut source)
from prelude.RIO.Internal import stateRefL  #5 (line in Coconut source)
from prelude.RIO.Internal import writeRefL  #5 (line in Coconut source)
from prelude.RIO.Prelude.Display import display  #23 (line in Coconut source)
from prelude.RIO.Prelude.Display import textDisplay  #23 (line in Coconut source)
from prelude.RIO.Prelude.Display import displayShow  #23 (line in Coconut source)
from prelude.RIO.Prelude.Display import displayBytesUtf8  #23 (line in Coconut source)
from prelude.RIO.Prelude.Display import utf8BuilderToText  #23 (line in Coconut source)
from prelude.RIO.Prelude.Display import utf8BuilderToLazyText  #23 (line in Coconut source)
from prelude.RIO.Prelude.Display import writeFileUtf8Builder  #23 (line in Coconut source)
from prelude.RIO.Prelude.Display import Utf8Builder  #23 (line in Coconut source)
from prelude.RIO.Prelude.Extra import mapMaybeA  #33 (line in Coconut source)
from prelude.RIO.Prelude.Extra import fromFirst  #33 (line in Coconut source)
from prelude.RIO.Prelude.Extra import forMaybeA  #33 (line in Coconut source)
from prelude.RIO.Prelude.Extra import forMaybeM  #33 (line in Coconut source)
from prelude.RIO.Prelude.Extra import foldMapM  #33 (line in Coconut source)
from prelude.RIO.Prelude.IO import readFileBinary  #40 (line in Coconut source)
from prelude.RIO.Prelude.IO import writeFileBinary  #40 (line in Coconut source)
from prelude.RIO.Prelude.IO import hPutBuilder  #40 (line in Coconut source)
from prelude.RIO.Prelude.IO import readFileUtf8  #40 (line in Coconut source)
from prelude.RIO.Prelude.IO import writeFileUtf8  #40 (line in Coconut source)
from prelude.RIO.Prelude.IO import withLazyFile  #40 (line in Coconut source)
from prelude.RIO.Prelude.IO import withLazyFileUtf8  #40 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LevelDebug  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LevelError  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LevelInfo  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LevelOther  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LevelWarn  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LogLevel  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LogSource  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import CallStack  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LogColors  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LogOptions  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logOptionsMemory  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logOptionsHandle  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogMinLevel  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogMinLevelIO  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogVerboseFormat  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogVerboseFormatIO  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogTerminal  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogUseTime  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogUseColor  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogUseLoc  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogFormat  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogLevelColors  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogSecondaryColor  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import setLogAccentColors  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LogFunc  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import mkLogFunc  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logFuncL  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import displayCallStack  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import newLogFunc  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import withLogFunc  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logGeneric  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logDebug  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logInfo  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logWarn  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logError  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logOther  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logDebugS  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logInfoS  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logWarnS  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logErrorS  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logOtherS  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logSticky  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logStickyDone  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import noLogging  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logFuncUseColorL  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logFuncLogLevelColorsL  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logFuncSecondaryColorL  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logFuncAccentColorsL  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import GLogFunc  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import mkGLogFunc  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import contramapGLogFunc  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import contramapMaybeGLogFunc  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import gLogFuncL  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import glog  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import getLogLevel  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import getLogSource  #49 (line in Coconut source)
from prelude.RIO.Prelude.Logger import gLogFuncClassic  #49 (line in Coconut source)
from prelude.RIO.Prelude.Simple import SimpleApp  #108 (line in Coconut source)
from prelude.RIO.Prelude.Simple import mkSimpleApp  #108 (line in Coconut source)
from prelude.RIO.Prelude.Simple import runSimpleApp  #108 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceIO  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceEventIO  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceMarkerIO  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceShowIO  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceShowEventIO  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceShowMarkerIO  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceDisplayIO  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceDisplayM  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceDisplayEventIO  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceDisplayMarkerIO  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceShowEvent  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceShowMarker  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceShowStack  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceDisplay  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceDisplayId  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceDisplayEvent  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceDisplayMarker  #113 (line in Coconut source)
from prelude.RIO.Prelude.Trace import traceDisplayStack  #113 (line in Coconut source)
from prelude.RIO.Prelude.URef import URef  #133 (line in Coconut source)
from prelude.RIO.Prelude.URef import IOURef  #133 (line in Coconut source)
from prelude.RIO.Prelude.URef import newURef  #133 (line in Coconut source)
from prelude.RIO.Prelude.URef import readURef  #133 (line in Coconut source)
from prelude.RIO.Prelude.URef import writeURef  #133 (line in Coconut source)
from prelude.RIO.Prelude.URef import modifyURef  #133 (line in Coconut source)
from prelude import _coconut_op_U3c_U26_U3e  #141 (line in Coconut source)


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
