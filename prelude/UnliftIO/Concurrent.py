#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdf476594

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/UnliftIO/Concurrent.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
UnliftIO.Concurrent (the unliftio package): Control.Concurrent, for any
MonadUnliftIO.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Control.Concurrent import rtsSupportsBoundThreads  # NOQA (re-exported)  #9 (line in Coconut source)
import prelude.Control.Concurrent as _Concurrent  #13 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import lifted  #14 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import unlifted  #14 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import _with_unmask  #15 (line in Coconut source)
from prelude.UnliftIO.Chan import Chan  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.UnliftIO.Chan import newChan  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.UnliftIO.Chan import writeChan  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.UnliftIO.Chan import readChan  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.UnliftIO.Chan import dupChan  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.UnliftIO.Chan import getChanContents  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.UnliftIO.Chan import writeList2Chan  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.UnliftIO.MVar import MVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.UnliftIO.MVar import newEmptyMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.UnliftIO.MVar import newMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.UnliftIO.MVar import takeMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.UnliftIO.MVar import putMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.UnliftIO.MVar import readMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.UnliftIO.MVar import swapMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.UnliftIO.MVar import tryTakeMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.UnliftIO.MVar import tryPutMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.UnliftIO.MVar import isEmptyMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.UnliftIO.MVar import withMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.UnliftIO.MVar import withMVarMasked  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.UnliftIO.MVar import modifyMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.UnliftIO.MVar import modifyMVar_  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.UnliftIO.MVar import modifyMVarMasked  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.UnliftIO.MVar import modifyMVarMasked_  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.UnliftIO.MVar import tryReadMVar  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.UnliftIO.MVar import mkWeakMVar  # NOQA (re-exported)  #25 (line in Coconut source)

myThreadId: T.Any = liftIO(_Concurrent.myThreadId)  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)
getNumCapabilities: T.Any = liftIO(_Concurrent.getNumCapabilities)  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
yield_: T.Any = liftIO(_Concurrent.yield_)  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)
isCurrentThreadBound: T.Any = liftIO(_Concurrent.isCurrentThreadBound)  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
killThread = lifted(_Concurrent.killThread)  #50 (line in Coconut source)
throwTo = lifted(_Concurrent.throwTo)  #51 (line in Coconut source)
threadCapability = lifted(_Concurrent.threadCapability)  #52 (line in Coconut source)
threadDelay = lifted(_Concurrent.threadDelay)  #53 (line in Coconut source)
threadWaitRead = lifted(_Concurrent.threadWaitRead)  #54 (line in Coconut source)
threadWaitWrite = lifted(_Concurrent.threadWaitWrite)  #55 (line in Coconut source)
mkWeakThreadId = lifted(_Concurrent.mkWeakThreadId)  #56 (line in Coconut source)

# (taking actions, in the arguments with these positions)
forkIO = unlifted(_Concurrent.forkIO, 0)  #59 (line in Coconut source)
forkFinally = unlifted(_Concurrent.forkFinally, 0, 1)  #60 (line in Coconut source)
forkOn = unlifted(_Concurrent.forkOn, 1)  #61 (line in Coconut source)
forkOS = unlifted(_Concurrent.forkOS, 0)  #62 (line in Coconut source)
runInBoundThread = unlifted(_Concurrent.runInBoundThread, 0)  #63 (line in Coconut source)
runInUnboundThread = unlifted(_Concurrent.runInUnboundThread, 0)  #64 (line in Coconut source)

# (taking functions that get another one, which runs an action unmasked)
forkIOWithUnmask = _with_unmask(_Concurrent.forkIOWithUnmask, 0)  #67 (line in Coconut source)
forkOnWithUnmask = _with_unmask(_Concurrent.forkOnWithUnmask, 1)  #68 (line in Coconut source)


__all__ = [  #71 (line in Coconut source)
    "ThreadId",  #72 (line in Coconut source)
    "myThreadId",  #73 (line in Coconut source)
    "forkIO",  #74 (line in Coconut source)
    "forkFinally",  #75 (line in Coconut source)
    "killThread",  #76 (line in Coconut source)
    "throwTo",  #77 (line in Coconut source)
    "forkOn",  #78 (line in Coconut source)
    "getNumCapabilities",  #79 (line in Coconut source)
    "threadCapability",  #80 (line in Coconut source)
    "yield_",  #81 (line in Coconut source)
    "threadDelay",  #82 (line in Coconut source)
    "threadWaitRead",  #83 (line in Coconut source)
    "threadWaitWrite",  #84 (line in Coconut source)
    "rtsSupportsBoundThreads",  #85 (line in Coconut source)
    "forkOS",  #86 (line in Coconut source)
    "isCurrentThreadBound",  #87 (line in Coconut source)
    "runInBoundThread",  #88 (line in Coconut source)
    "runInUnboundThread",  #89 (line in Coconut source)
    "mkWeakThreadId",  #90 (line in Coconut source)
    "forkIOWithUnmask",  #91 (line in Coconut source)
    "forkOnWithUnmask",  #92 (line in Coconut source)
    "Chan",  #93 (line in Coconut source)
    "newChan",  #94 (line in Coconut source)
    "writeChan",  #95 (line in Coconut source)
    "readChan",  #96 (line in Coconut source)
    "dupChan",  #97 (line in Coconut source)
    "getChanContents",  #98 (line in Coconut source)
    "writeList2Chan",  #99 (line in Coconut source)
    "MVar",  #100 (line in Coconut source)
    "newEmptyMVar",  #101 (line in Coconut source)
    "newMVar",  #102 (line in Coconut source)
    "takeMVar",  #103 (line in Coconut source)
    "putMVar",  #104 (line in Coconut source)
    "readMVar",  #105 (line in Coconut source)
    "swapMVar",  #106 (line in Coconut source)
    "tryTakeMVar",  #107 (line in Coconut source)
    "tryPutMVar",  #108 (line in Coconut source)
    "isEmptyMVar",  #109 (line in Coconut source)
    "withMVar",  #110 (line in Coconut source)
    "withMVarMasked",  #111 (line in Coconut source)
    "modifyMVar",  #112 (line in Coconut source)
    "modifyMVar_",  #113 (line in Coconut source)
    "modifyMVarMasked",  #114 (line in Coconut source)
    "modifyMVarMasked_",  #115 (line in Coconut source)
    "tryReadMVar",  #116 (line in Coconut source)
    "mkWeakMVar"]  #117 (line in Coconut source)
