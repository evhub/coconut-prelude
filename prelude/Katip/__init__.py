#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2501100c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Katip/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Katip (the katip package): structured logging. A message has a severity and a
namespace, and whatever else is worth knowing, as data rather than in its text;
scribes, each on a thread of its own, write it as text or as JSON:

    from prelude import do, pure, IO, Unit
    from prelude import operator <>
    from prelude.Control.Exception import bracket
    from prelude.Katip import *
    from prelude.System.IO import stdout

    @do
    async def main_() -> KatipContextT[IO, Unit]:
        await logFM(InfoS(), "Started")
        await katipAddNamespace("db", katipAddContext(sl("table", "users"), query()))
        return logLocM(WarningS(), "Nothing to do")  # says where this is, too

    @do
    async def setup() -> IO[LogEnv]:
        scribe = await mkHandleScribe(ColorIfTerminal(), stdout, permitItem$(InfoS()), V2())
        env = await initLogEnv("my-program", "production")
        return registerScribe("stdout", scribe, defaultScribeSettings, env)

    bracket(setup(), closeScribes, env => runKatipContextT(env, sl("version", 3), "main", main_()))

which logs lines such as

    [2026-05-11 21:01:15][my-program.main.db][Info][host][PID 1724][ThreadId 1724][table:users][version:3] Querying

Actions that log work in any monad that's made from a KatipContextT, or that
defines the methods of Katip and KatipContext itself: a MonadNewtype$
(see prelude.Control.Monad.Newtype) around one does.

What can come with a message (Haskell's LogItem) is a mapping, sl(key, value),
(), or anything with a __payloadKeys__(verbosity) method that says which parts
of its JSON to log. logLoc and logLocM do what Haskell's logT and logTM, which
are Template Haskell, do.
"""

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



from prelude.Katip.Core import itemApp  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import itemEnv  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import itemSeverity  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import itemThread  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import itemHost  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import itemProcess  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import itemPayload  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import itemMessage  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import itemTime  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import itemNamespace  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import itemLoc  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import logEnvHost  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import logEnvPid  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import logEnvApp  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import logEnvEnv  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import logEnvTimer  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import logEnvScribes  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import scribeBufferSize  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import defaultScribeSettings  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import getLogEnv  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import logT  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import logStr  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import initLogEnv  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import registerScribe  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import Namespace  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import Namespaced  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import namespace  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import Environment  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import ThreadIdText  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import LogStr  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import Severity  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import DebugS  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import InfoS  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import NoticeS  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import WarningS  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import ErrorS  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import CriticalS  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import AlertS  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import EmergencyS  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import Verbosity  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import V0  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import V1  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import V2  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import V3  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import renderSeverity  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import textToSeverity  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import ls  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import showLS  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import Loc  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import getLoc  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import Item  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import PayloadSelection  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import AllKeys  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import SomeKeys  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import payloadKeys  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import SimpleLogPayload  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import sl  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import payloadObject  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import itemJson  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import PermitFunc  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import permitItem  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import permitAND  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import permitOR  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import Scribe  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import LogEnv  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import unregisterScribe  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import clearScribes  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import closeScribe  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import closeScribes  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import Katip  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import localLogEnv  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import katipNoLogging  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import KatipT  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import runKatipT  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import logItem  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import logKatipItem  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import logF  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import logMsg  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import logLoc  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Core import logException  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Katip.Monadic import getKatipContext  # NOQA (re-exported)  #122 (line in Coconut source)
from prelude.Katip.Monadic import getKatipNamespace  # NOQA (re-exported)  #122 (line in Coconut source)
from prelude.Katip.Monadic import logTM  # NOQA (re-exported)  #122 (line in Coconut source)
from prelude.Katip.Monadic import LogContexts  # NOQA (re-exported)  #122 (line in Coconut source)
from prelude.Katip.Monadic import liftPayload  # NOQA (re-exported)  #122 (line in Coconut source)
from prelude.Katip.Monadic import KatipContext  # NOQA (re-exported)  #122 (line in Coconut source)
from prelude.Katip.Monadic import localKatipContext  # NOQA (re-exported)  #122 (line in Coconut source)
from prelude.Katip.Monadic import localKatipNamespace  # NOQA (re-exported)  #122 (line in Coconut source)
from prelude.Katip.Monadic import katipAddNamespace  # NOQA (re-exported)  #122 (line in Coconut source)
from prelude.Katip.Monadic import katipAddContext  # NOQA (re-exported)  #122 (line in Coconut source)
from prelude.Katip.Monadic import logItemM  # NOQA (re-exported)  #122 (line in Coconut source)
from prelude.Katip.Monadic import logFM  # NOQA (re-exported)  #122 (line in Coconut source)
from prelude.Katip.Monadic import logLocM  # NOQA (re-exported)  #122 (line in Coconut source)
from prelude.Katip.Monadic import logExceptionM  # NOQA (re-exported)  #122 (line in Coconut source)
from prelude.Katip.Monadic import KatipContextT  # NOQA (re-exported)  #122 (line in Coconut source)
from prelude.Katip.Monadic import runKatipContextT  # NOQA (re-exported)  #122 (line in Coconut source)
from prelude.Katip.Scribes.Handle import mkHandleScribeWithFormatter  # NOQA (re-exported)  #140 (line in Coconut source)
from prelude.Katip.Scribes.Handle import mkFileScribe  # NOQA (re-exported)  #140 (line in Coconut source)
from prelude.Katip.Scribes.Handle import ItemFormatter  # NOQA (re-exported)  #140 (line in Coconut source)
from prelude.Katip.Scribes.Handle import ColorStrategy  # NOQA (re-exported)  #140 (line in Coconut source)
from prelude.Katip.Scribes.Handle import ColorLog  # NOQA (re-exported)  #140 (line in Coconut source)
from prelude.Katip.Scribes.Handle import ColorIfTerminal  # NOQA (re-exported)  #140 (line in Coconut source)
from prelude.Katip.Scribes.Handle import bracketFormat  # NOQA (re-exported)  #140 (line in Coconut source)
from prelude.Katip.Scribes.Handle import jsonFormat  # NOQA (re-exported)  #140 (line in Coconut source)
from prelude.Katip.Scribes.Handle import mkHandleScribe  # NOQA (re-exported)  #140 (line in Coconut source)

__all__ = [  #152 (line in Coconut source)
    "itemApp",  #153 (line in Coconut source)
    "itemEnv",  #154 (line in Coconut source)
    "itemSeverity",  #155 (line in Coconut source)
    "itemThread",  #156 (line in Coconut source)
    "itemHost",  #157 (line in Coconut source)
    "itemProcess",  #158 (line in Coconut source)
    "itemPayload",  #159 (line in Coconut source)
    "itemMessage",  #160 (line in Coconut source)
    "itemTime",  #161 (line in Coconut source)
    "itemNamespace",  #162 (line in Coconut source)
    "itemLoc",  #163 (line in Coconut source)
    "logEnvHost",  #164 (line in Coconut source)
    "logEnvPid",  #165 (line in Coconut source)
    "logEnvApp",  #166 (line in Coconut source)
    "logEnvEnv",  #167 (line in Coconut source)
    "logEnvTimer",  #168 (line in Coconut source)
    "logEnvScribes",  #169 (line in Coconut source)
    "scribeBufferSize",  #170 (line in Coconut source)
    "defaultScribeSettings",  #171 (line in Coconut source)
    "getLogEnv",  #172 (line in Coconut source)
    "logT",  #173 (line in Coconut source)
    "logStr",  #174 (line in Coconut source)
    "initLogEnv",  #175 (line in Coconut source)
    "registerScribe",  #176 (line in Coconut source)
    "Namespace",  #177 (line in Coconut source)
    "Namespaced",  #178 (line in Coconut source)
    "namespace",  #179 (line in Coconut source)
    "Environment",  #180 (line in Coconut source)
    "ThreadIdText",  #181 (line in Coconut source)
    "LogStr",  #182 (line in Coconut source)
    "Severity",  #183 (line in Coconut source)
    "DebugS",  #184 (line in Coconut source)
    "InfoS",  #185 (line in Coconut source)
    "NoticeS",  #186 (line in Coconut source)
    "WarningS",  #187 (line in Coconut source)
    "ErrorS",  #188 (line in Coconut source)
    "CriticalS",  #189 (line in Coconut source)
    "AlertS",  #190 (line in Coconut source)
    "EmergencyS",  #191 (line in Coconut source)
    "Verbosity",  #192 (line in Coconut source)
    "V0",  #193 (line in Coconut source)
    "V1",  #194 (line in Coconut source)
    "V2",  #195 (line in Coconut source)
    "V3",  #196 (line in Coconut source)
    "renderSeverity",  #197 (line in Coconut source)
    "textToSeverity",  #198 (line in Coconut source)
    "ls",  #199 (line in Coconut source)
    "showLS",  #200 (line in Coconut source)
    "Loc",  #201 (line in Coconut source)
    "getLoc",  #202 (line in Coconut source)
    "Item",  #203 (line in Coconut source)
    "PayloadSelection",  #204 (line in Coconut source)
    "AllKeys",  #205 (line in Coconut source)
    "SomeKeys",  #206 (line in Coconut source)
    "payloadKeys",  #207 (line in Coconut source)
    "SimpleLogPayload",  #208 (line in Coconut source)
    "sl",  #209 (line in Coconut source)
    "payloadObject",  #210 (line in Coconut source)
    "itemJson",  #211 (line in Coconut source)
    "PermitFunc",  #212 (line in Coconut source)
    "permitItem",  #213 (line in Coconut source)
    "permitAND",  #214 (line in Coconut source)
    "permitOR",  #215 (line in Coconut source)
    "Scribe",  #216 (line in Coconut source)
    "LogEnv",  #217 (line in Coconut source)
    "unregisterScribe",  #218 (line in Coconut source)
    "clearScribes",  #219 (line in Coconut source)
    "closeScribe",  #220 (line in Coconut source)
    "closeScribes",  #221 (line in Coconut source)
    "Katip",  #222 (line in Coconut source)
    "localLogEnv",  #223 (line in Coconut source)
    "katipNoLogging",  #224 (line in Coconut source)
    "KatipT",  #225 (line in Coconut source)
    "runKatipT",  #226 (line in Coconut source)
    "logItem",  #227 (line in Coconut source)
    "logKatipItem",  #228 (line in Coconut source)
    "logF",  #229 (line in Coconut source)
    "logMsg",  #230 (line in Coconut source)
    "logLoc",  #231 (line in Coconut source)
    "logException",  #232 (line in Coconut source)
    "getKatipContext",  #233 (line in Coconut source)
    "getKatipNamespace",  #234 (line in Coconut source)
    "logTM",  #235 (line in Coconut source)
    "LogContexts",  #236 (line in Coconut source)
    "liftPayload",  #237 (line in Coconut source)
    "KatipContext",  #238 (line in Coconut source)
    "localKatipContext",  #239 (line in Coconut source)
    "localKatipNamespace",  #240 (line in Coconut source)
    "katipAddNamespace",  #241 (line in Coconut source)
    "katipAddContext",  #242 (line in Coconut source)
    "logItemM",  #243 (line in Coconut source)
    "logFM",  #244 (line in Coconut source)
    "logLocM",  #245 (line in Coconut source)
    "logExceptionM",  #246 (line in Coconut source)
    "KatipContextT",  #247 (line in Coconut source)
    "runKatipContextT",  #248 (line in Coconut source)
    "mkHandleScribeWithFormatter",  #249 (line in Coconut source)
    "mkFileScribe",  #250 (line in Coconut source)
    "ItemFormatter",  #251 (line in Coconut source)
    "ColorStrategy",  #252 (line in Coconut source)
    "ColorLog",  #253 (line in Coconut source)
    "ColorIfTerminal",  #254 (line in Coconut source)
    "bracketFormat",  #255 (line in Coconut source)
    "jsonFormat",  #256 (line in Coconut source)
    "mkHandleScribe"]  #257 (line in Coconut source)
