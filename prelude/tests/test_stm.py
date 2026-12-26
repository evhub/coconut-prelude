#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfe312c06

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_stm.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for how transactions wait to be retried."""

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



import time  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

from prelude import bind  #6 (line in Coconut source)
from prelude import seqM  #6 (line in Coconut source)
from prelude import unIO  #6 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #7 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #8 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #8 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #8 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import modifyTVar  #9 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import newTVarIO  #9 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import readTVar  #9 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import writeTVar  #9 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #15 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #16 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #16 (line in Coconut source)
from prelude.Control.Monad.STM import check  #16 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #16 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #17 (line in Coconut source)
from prelude.Data.IORef import newIORef  #17 (line in Coconut source)
from prelude.Data.IORef import readIORef  #17 (line in Coconut source)


def waiting(tvar: T.Any) -> int:  #20 (line in Coconut source)
    return len(tvar._waiters)  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waiting)  #20 (line in Coconut source)


def test_retry_waits_only_for_what_was_read() -> None:  #23 (line in Coconut source)
    read, unread, in_first = [unIO(newTVarIO(0)) for _ in range(3)]  #24 (line in Coconut source)
    runs = unIO(newIORef(0))  #25 (line in Coconut source)

    @_coconut_tco  #27 (line in Coconut source)
    def counted(stm: T.Any) -> T.Any:  #27 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(STM(lambda log: (unIO(modifyIORef(runs, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), log)), stm)  #28 (line in Coconut source)

    # it's waiting for everything that it read, even in a branch that retried
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(counted, None, lambda: {"T": lambda: T})  #27 (line in Coconut source)


    first = (bind)(readTVar(in_first), (lambda x: check(x > 0)))  #32 (line in Coconut source)
    second = (bind)(readTVar(read), (lambda x: check(x > 0)))  #33 (line in Coconut source)
    done = unIO(newEmptyMVar)  #34 (line in Coconut source)
    unIO(forkIO((seqM)(atomically(counted(orElse(first, second))), putMVar(done, ()))))  #35 (line in Coconut source)
    while not waiting(read):  #36 (line in Coconut source)
        time.sleep(0.001)  #37 (line in Coconut source)
    assert (waiting(read), waiting(unread), waiting(in_first)) == (1, 0, 1)  #38 (line in Coconut source)
    unIO(replicateM_(50, atomically(modifyTVar(unread, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))))  #39 (line in Coconut source)
    time.sleep(0.15)  #40 (line in Coconut source)
    assert unIO(readIORef(runs)) == 1  #41 (line in Coconut source)
    # a change that isn't enough runs it again, and then it waits again
    unIO(atomically(writeTVar(read, 0)))  #43 (line in Coconut source)
    while unIO(readIORef(runs)) < 2 or not waiting(read):  #44 (line in Coconut source)
        time.sleep(0.001)  #45 (line in Coconut source)
    unIO((seqM)(atomically(writeTVar(in_first, 1)), takeMVar(done)))  #46 (line in Coconut source)
    assert unIO(readIORef(runs)) == 3 and (waiting(read), waiting(in_first)) == (0, 0)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_retry_waits_only_for_what_was_read)  #23 (line in Coconut source)


def test_changing_a_value_in_place() -> None:  #50 (line in Coconut source)
    # Python's lists can be changed without being replaced
    xs = unIO(newTVarIO([]))  #52 (line in Coconut source)
    done = unIO(newEmptyMVar)  #53 (line in Coconut source)
    unIO(  #54 (line in Coconut source)
        forkIO(  #55 (line in Coconut source)
            (seqM)(  #57 (line in Coconut source)
            atomically((bind)(readTVar(xs), (lambda ys: check(len(ys) > 0)))),  #56 (line in Coconut source)
            putMVar(done, "seen"))))  #57 (line in Coconut source)
    while not waiting(xs):  #60 (line in Coconut source)
        time.sleep(0.001)  #61 (line in Coconut source)
    unIO(atomically(modifyTVar(xs, lambda ys: ident(ys, side_effect=((lambda _coconut_obj: _coconut_obj.append(1)) if TYPE_CHECKING else _coconut.operator.methodcaller("append", 1))))))  #62 (line in Coconut source)
    assert unIO(takeMVar(done)) == "seen"  #63 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_changing_a_value_in_place)  #50 (line in Coconut source)
