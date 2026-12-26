#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd6cd60f6

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/UnliftIO/STM.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
UnliftIO.STM (the unliftio package): Control.Concurrent.STM, where the
functions that return IOs, such as atomically, are for any MonadIO. retry and
check are named retrySTM and checkSTM here, as in Haskell.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import orElse  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import modifyTVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import modifyTVar_  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import stateTVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import swapTVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import TMVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTMVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import newEmptyTMVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import takeTMVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import putTMVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTMVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTMVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import tryReadTMVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import swapTMVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import tryTakeTMVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import tryPutTMVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import isEmptyTMVar  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import TChan  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTChan  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import newBroadcastTChan  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import dupTChan  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import cloneTChan  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTChan  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import tryReadTChan  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import peekTChan  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import tryPeekTChan  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTChan  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import unGetTChan  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import isEmptyTChan  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import TQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import tryReadTQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import peekTQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import tryPeekTQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import unGetTQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import isEmptyTQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import TBQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTBQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTBQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import tryReadTBQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import flushTBQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import peekTBQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import tryPeekTBQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTBQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import unGetTBQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import lengthTBQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import isEmptyTBQueue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM import isFullTBQueue  # NOQA (re-exported)  #10 (line in Coconut source)
import prelude.Control.Concurrent.STM as _STM  #67 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import lifted  #68 (line in Coconut source)
from prelude.Control.Concurrent.STM import retry as retrySTM  #69 (line in Coconut source)
from prelude.Control.Concurrent.STM import check as checkSTM  #69 (line in Coconut source)

newEmptyTMVarIO: T.Any = liftIO(_STM.newEmptyTMVarIO)  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)
newTChanIO: T.Any = liftIO(_STM.newTChanIO)  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)
newBroadcastTChanIO: T.Any = liftIO(_STM.newBroadcastTChanIO)  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
newTQueueIO: T.Any = liftIO(_STM.newTQueueIO)  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
atomically = lifted(_STM.atomically)  #75 (line in Coconut source)
newTVarIO = lifted(_STM.newTVarIO)  #76 (line in Coconut source)
readTVarIO = lifted(_STM.readTVarIO)  #77 (line in Coconut source)
registerDelay = lifted(_STM.registerDelay)  #78 (line in Coconut source)
newTMVarIO = lifted(_STM.newTMVarIO)  #79 (line in Coconut source)
newTBQueueIO = lifted(_STM.newTBQueueIO)  #80 (line in Coconut source)


__all__ = [  #83 (line in Coconut source)
    "STM",  #84 (line in Coconut source)
    "atomically",  #85 (line in Coconut source)
    "orElse",  #86 (line in Coconut source)
    "TVar",  #87 (line in Coconut source)
    "newTVarIO",  #88 (line in Coconut source)
    "readTVarIO",  #89 (line in Coconut source)
    "newTVar",  #90 (line in Coconut source)
    "readTVar",  #91 (line in Coconut source)
    "writeTVar",  #92 (line in Coconut source)
    "modifyTVar",  #93 (line in Coconut source)
    "modifyTVar_",  #94 (line in Coconut source)
    "stateTVar",  #95 (line in Coconut source)
    "swapTVar",  #96 (line in Coconut source)
    "registerDelay",  #97 (line in Coconut source)
    "TMVar",  #98 (line in Coconut source)
    "newTMVar",  #99 (line in Coconut source)
    "newEmptyTMVar",  #100 (line in Coconut source)
    "newTMVarIO",  #101 (line in Coconut source)
    "newEmptyTMVarIO",  #102 (line in Coconut source)
    "takeTMVar",  #103 (line in Coconut source)
    "putTMVar",  #104 (line in Coconut source)
    "readTMVar",  #105 (line in Coconut source)
    "writeTMVar",  #106 (line in Coconut source)
    "tryReadTMVar",  #107 (line in Coconut source)
    "swapTMVar",  #108 (line in Coconut source)
    "tryTakeTMVar",  #109 (line in Coconut source)
    "tryPutTMVar",  #110 (line in Coconut source)
    "isEmptyTMVar",  #111 (line in Coconut source)
    "TChan",  #112 (line in Coconut source)
    "newTChan",  #113 (line in Coconut source)
    "newTChanIO",  #114 (line in Coconut source)
    "newBroadcastTChan",  #115 (line in Coconut source)
    "newBroadcastTChanIO",  #116 (line in Coconut source)
    "dupTChan",  #117 (line in Coconut source)
    "cloneTChan",  #118 (line in Coconut source)
    "readTChan",  #119 (line in Coconut source)
    "tryReadTChan",  #120 (line in Coconut source)
    "peekTChan",  #121 (line in Coconut source)
    "tryPeekTChan",  #122 (line in Coconut source)
    "writeTChan",  #123 (line in Coconut source)
    "unGetTChan",  #124 (line in Coconut source)
    "isEmptyTChan",  #125 (line in Coconut source)
    "TQueue",  #126 (line in Coconut source)
    "newTQueue",  #127 (line in Coconut source)
    "newTQueueIO",  #128 (line in Coconut source)
    "readTQueue",  #129 (line in Coconut source)
    "tryReadTQueue",  #130 (line in Coconut source)
    "peekTQueue",  #131 (line in Coconut source)
    "tryPeekTQueue",  #132 (line in Coconut source)
    "writeTQueue",  #133 (line in Coconut source)
    "unGetTQueue",  #134 (line in Coconut source)
    "isEmptyTQueue",  #135 (line in Coconut source)
    "TBQueue",  #136 (line in Coconut source)
    "newTBQueue",  #137 (line in Coconut source)
    "newTBQueueIO",  #138 (line in Coconut source)
    "readTBQueue",  #139 (line in Coconut source)
    "tryReadTBQueue",  #140 (line in Coconut source)
    "flushTBQueue",  #141 (line in Coconut source)
    "peekTBQueue",  #142 (line in Coconut source)
    "tryPeekTBQueue",  #143 (line in Coconut source)
    "writeTBQueue",  #144 (line in Coconut source)
    "unGetTBQueue",  #145 (line in Coconut source)
    "lengthTBQueue",  #146 (line in Coconut source)
    "isEmptyTBQueue",  #147 (line in Coconut source)
    "isFullTBQueue",  #148 (line in Coconut source)
    "retrySTM",  #149 (line in Coconut source)
    "checkSTM"]  #150 (line in Coconut source)
