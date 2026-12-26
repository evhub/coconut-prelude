#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8a7318b7

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Control/Concurrent/STM/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.STM: software transactional memory (the stm package).

An STM action reads and writes TVars; atomically(stm) runs it as a single
atomic IO action. retry blocks the transaction until another one commits,
and orElse(a, b) runs b if a retries. Transactions are run one at a time
under a global lock, which makes them trivially atomic and isolated (Python
threads don't run Python code in parallel anyway), and like IO, State, and
the transformers, STM runs long chains of binds in constant stack space.

    @do
    def transfer(src, dst, n):
        balance = yield readTVar(src)
        yield check(balance >= n)
        yield modifyTVar(src, (.-n))
        yield modifyTVar(dst, (.+n))

This module re-exports Control.Monad.STM and the TVar, TMVar, TChan,
TQueue, TBQueue, and TSem modules under Control.Concurrent.STM. Since the
package's TVar, TChan, ... are the types, which hide the submodules of the
same names, import from the submodules with from-imports:
    from prelude.Control.Concurrent.STM.TChan import newTChanIO, readTChan
"""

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



from prelude.Control.Monad.STM import STM  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Monad.STM import asSTM  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Monad.STM import retry  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Monad.STM import check  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Monad.STM import catchSTM  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import TVar  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import newTVar  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import newTVarIO  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import readTVar  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import readTVarIO  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import writeTVar  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import modifyTVar  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import modifyTVar_  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import stateTVar  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import swapTVar  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import registerDelay  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import TMVar  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newTMVar  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newEmptyTMVar  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newTMVarIO  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newEmptyTMVarIO  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import takeTMVar  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import tryTakeTMVar  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import readTMVar  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import tryReadTMVar  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import putTMVar  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import tryPutTMVar  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import swapTMVar  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import writeTMVar  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import isEmptyTMVar  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import TChan  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import newTChan  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import newTChanIO  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import newBroadcastTChan  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import newBroadcastTChanIO  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import writeTChan  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import readTChan  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import tryReadTChan  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import peekTChan  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import tryPeekTChan  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import dupTChan  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import cloneTChan  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import unGetTChan  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import isEmptyTChan  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import TQueue  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueue  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueueIO  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import writeTQueue  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import readTQueue  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import tryReadTQueue  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import flushTQueue  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import peekTQueue  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import tryPeekTQueue  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import unGetTQueue  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import isEmptyTQueue  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import TBQueue  # NOQA (re-exported)  #93 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import newTBQueue  # NOQA (re-exported)  #93 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import newTBQueueIO  # NOQA (re-exported)  #93 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import writeTBQueue  # NOQA (re-exported)  #93 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import readTBQueue  # NOQA (re-exported)  #93 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import tryReadTBQueue  # NOQA (re-exported)  #93 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import flushTBQueue  # NOQA (re-exported)  #93 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import peekTBQueue  # NOQA (re-exported)  #93 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import tryPeekTBQueue  # NOQA (re-exported)  #93 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import unGetTBQueue  # NOQA (re-exported)  #93 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import lengthTBQueue  # NOQA (re-exported)  #93 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import isEmptyTBQueue  # NOQA (re-exported)  #93 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import isFullTBQueue  # NOQA (re-exported)  #93 (line in Coconut source)
from prelude.Control.Concurrent.STM.TSem import TSem  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Control.Concurrent.STM.TSem import newTSem  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Control.Concurrent.STM.TSem import newTSemIO  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Control.Concurrent.STM.TSem import waitTSem  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Control.Concurrent.STM.TSem import signalTSem  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Control.Concurrent.STM.TSem import signalTSemN  # NOQA (re-exported)  #108 (line in Coconut source)


__all__ = [  #118 (line in Coconut source)
    "STM",  #119 (line in Coconut source)
    "asSTM",  #120 (line in Coconut source)
    "atomically",  #121 (line in Coconut source)
    "retry",  #122 (line in Coconut source)
    "orElse",  #123 (line in Coconut source)
    "check",  #124 (line in Coconut source)
    "throwSTM",  #125 (line in Coconut source)
    "catchSTM",  #126 (line in Coconut source)
    "TVar",  #127 (line in Coconut source)
    "newTVar",  #128 (line in Coconut source)
    "newTVarIO",  #129 (line in Coconut source)
    "readTVar",  #130 (line in Coconut source)
    "readTVarIO",  #131 (line in Coconut source)
    "writeTVar",  #132 (line in Coconut source)
    "modifyTVar",  #133 (line in Coconut source)
    "modifyTVar_",  #134 (line in Coconut source)
    "stateTVar",  #135 (line in Coconut source)
    "swapTVar",  #136 (line in Coconut source)
    "registerDelay",  #137 (line in Coconut source)
    "TMVar",  #138 (line in Coconut source)
    "newTMVar",  #139 (line in Coconut source)
    "newEmptyTMVar",  #140 (line in Coconut source)
    "newTMVarIO",  #141 (line in Coconut source)
    "newEmptyTMVarIO",  #142 (line in Coconut source)
    "takeTMVar",  #143 (line in Coconut source)
    "tryTakeTMVar",  #144 (line in Coconut source)
    "readTMVar",  #145 (line in Coconut source)
    "tryReadTMVar",  #146 (line in Coconut source)
    "putTMVar",  #147 (line in Coconut source)
    "tryPutTMVar",  #148 (line in Coconut source)
    "swapTMVar",  #149 (line in Coconut source)
    "writeTMVar",  #150 (line in Coconut source)
    "isEmptyTMVar",  #151 (line in Coconut source)
    "TChan",  #152 (line in Coconut source)
    "newTChan",  #153 (line in Coconut source)
    "newTChanIO",  #154 (line in Coconut source)
    "newBroadcastTChan",  #155 (line in Coconut source)
    "newBroadcastTChanIO",  #156 (line in Coconut source)
    "writeTChan",  #157 (line in Coconut source)
    "readTChan",  #158 (line in Coconut source)
    "tryReadTChan",  #159 (line in Coconut source)
    "peekTChan",  #160 (line in Coconut source)
    "tryPeekTChan",  #161 (line in Coconut source)
    "dupTChan",  #162 (line in Coconut source)
    "cloneTChan",  #163 (line in Coconut source)
    "unGetTChan",  #164 (line in Coconut source)
    "isEmptyTChan",  #165 (line in Coconut source)
    "TQueue",  #166 (line in Coconut source)
    "newTQueue",  #167 (line in Coconut source)
    "newTQueueIO",  #168 (line in Coconut source)
    "writeTQueue",  #169 (line in Coconut source)
    "readTQueue",  #170 (line in Coconut source)
    "tryReadTQueue",  #171 (line in Coconut source)
    "flushTQueue",  #172 (line in Coconut source)
    "peekTQueue",  #173 (line in Coconut source)
    "tryPeekTQueue",  #174 (line in Coconut source)
    "unGetTQueue",  #175 (line in Coconut source)
    "isEmptyTQueue",  #176 (line in Coconut source)
    "TBQueue",  #177 (line in Coconut source)
    "newTBQueue",  #178 (line in Coconut source)
    "newTBQueueIO",  #179 (line in Coconut source)
    "writeTBQueue",  #180 (line in Coconut source)
    "readTBQueue",  #181 (line in Coconut source)
    "tryReadTBQueue",  #182 (line in Coconut source)
    "flushTBQueue",  #183 (line in Coconut source)
    "peekTBQueue",  #184 (line in Coconut source)
    "tryPeekTBQueue",  #185 (line in Coconut source)
    "unGetTBQueue",  #186 (line in Coconut source)
    "lengthTBQueue",  #187 (line in Coconut source)
    "isEmptyTBQueue",  #188 (line in Coconut source)
    "isFullTBQueue",  #189 (line in Coconut source)
    "TSem",  #190 (line in Coconut source)
    "newTSem",  #191 (line in Coconut source)
    "newTSemIO",  #192 (line in Coconut source)
    "waitTSem",  #193 (line in Coconut source)
    "signalTSem",  #194 (line in Coconut source)
    "signalTSemN"]  #195 (line in Coconut source)
