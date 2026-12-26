#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6f304b39

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_ghc_modules.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the GHC modules, weak pointers, and the other small modules and functions of base."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
import gc  #4 (line in Coconut source)
import logging  #5 (line in Coconut source)
import math  #6 (line in Coconut source)
import os  #7 (line in Coconut source)
import sys  #8 (line in Coconut source)

import prelude.Data.List as L  #10 (line in Coconut source)
import prelude.Data.List.NonEmpty as NE  #11 (line in Coconut source)
import prelude.System.Environment.Blank as Blank  #12 (line in Coconut source)
from prelude import IO  #13 (line in Coconut source)
from prelude import Just  #13 (line in Coconut source)
from prelude import nothing  #13 (line in Coconut source)
from prelude import unIO  #13 (line in Coconut source)
from prelude import do  #13 (line in Coconut source)
from prelude import show  #13 (line in Coconut source)
from prelude import liftA2  #13 (line in Coconut source)
from prelude import fmap  #13 (line in Coconut source)
from prelude import seqM  #13 (line in Coconut source)
from prelude import eq  #13 (line in Coconut source)
from prelude import lt  #13 (line in Coconut source)
from prelude import gt  #13 (line in Coconut source)
from prelude.Control.Applicative import WrappedMonad  #14 (line in Coconut source)
from prelude.Control.Applicative import WrappedArrow  #14 (line in Coconut source)
from prelude.Control.Arrow import Kleisli  #15 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #16 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #16 (line in Coconut source)
from prelude.Control.Concurrent import waitThread  #16 (line in Coconut source)
from prelude.Control.Concurrent import threadWaitRead  #16 (line in Coconut source)
from prelude.Control.Concurrent import mkWeakThreadId  #16 (line in Coconut source)
from prelude.Control.Concurrent import getNumCapabilities  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #24 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #24 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #24 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #24 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #24 (line in Coconut source)
from prelude.Control.Concurrent.MVar import mkWeakMVar  #24 (line in Coconut source)
from prelude.Control.Monad.ST import fixST  #32 (line in Coconut source)
from prelude.Control.Monad.ST import runST  #32 (line in Coconut source)
from prelude.Control.Monad.ST.Lazy import strictToLazyST  #33 (line in Coconut source)
from prelude.Control.Monad.ST.Unsafe import unsafeIOToST  #34 (line in Coconut source)
from prelude.Control.Monad.Writer.CPS import runWriter  #35 (line in Coconut source)
from prelude.Control.Monad.Writer.CPS import tell  #35 (line in Coconut source)
from prelude.Data.Containers.ListUtils import nubOrd  #36 (line in Coconut source)
from prelude.Data.Containers.ListUtils import nubOrdOn  #36 (line in Coconut source)
from prelude.Data.IORef import newIORef  #37 (line in Coconut source)
from prelude.Data.IORef import mkWeakIORef  #37 (line in Coconut source)
from prelude.Data.IORef import readIORef  #37 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #37 (line in Coconut source)
from prelude.Data.Int import Int  #38 (line in Coconut source)
from prelude.Data.Monoid import Sum  #39 (line in Coconut source)
from prelude.Data.Monoid import Any  #39 (line in Coconut source)
from prelude.Data.Semigroup import stimesIdempotentMonoid  #40 (line in Coconut source)
from prelude.Data.String import fromString  #41 (line in Coconut source)
from prelude.Data.Tuple import MkSolo  #42 (line in Coconut source)
from prelude.Data.Tuple import getSolo  #42 (line in Coconut source)
from prelude.Data.Type.Coercion import Coercion  #43 (line in Coconut source)
from prelude.Data.Type.Coercion import coerceWith  #43 (line in Coconut source)
from prelude.Data.Type.Coercion import sym  #43 (line in Coconut source)
from prelude.Data.Type.Equality import Refl  #44 (line in Coconut source)
from prelude.Data.Type.Equality import castWith  #44 (line in Coconut source)
from prelude.Data.Type.Equality import testEquality as equality  #44 (line in Coconut source)
from prelude.Data.Typeable import gcast  #45 (line in Coconut source)
from prelude.Data.Typeable import mkFunTy  #45 (line in Coconut source)
from prelude.Data.Typeable import typeRep  #45 (line in Coconut source)
from prelude.Data.Typeable import tyConPackage  #45 (line in Coconut source)
from prelude.Data.Typeable import typeRepTyCon  #45 (line in Coconut source)
from prelude.Data.Word import Word8  #46 (line in Coconut source)
from prelude.Data.Word import bitReverse8  #46 (line in Coconut source)
from prelude.Data.Word import bitReverse32  #46 (line in Coconut source)
from prelude.Debug.Trace import traceEvent  #47 (line in Coconut source)
from prelude.Debug.Trace import traceStack  #47 (line in Coconut source)
from prelude.GHC.Conc import threadStatus  #48 (line in Coconut source)
from prelude.GHC.Conc import labelThread  #48 (line in Coconut source)
from prelude.GHC.Conc import threadLabel  #48 (line in Coconut source)
from prelude.GHC.Conc import ThreadBlocked  #48 (line in Coconut source)
from prelude.GHC.Conc import ThreadFinished  #48 (line in Coconut source)
from prelude.GHC.Conc import BlockedOnMVar  #48 (line in Coconut source)
from prelude.GHC.Exts import the  #56 (line in Coconut source)
from prelude.GHC.Exts import sortWith  #56 (line in Coconut source)
from prelude.GHC.Exts import groupWith  #56 (line in Coconut source)
from prelude.GHC.Exts import fromList  #56 (line in Coconut source)
from prelude.GHC.Float import castDoubleToWord64  #57 (line in Coconut source)
from prelude.GHC.Float import castWord64ToDouble  #57 (line in Coconut source)
from prelude.GHC.Float import castFloatToWord32  #57 (line in Coconut source)
from prelude.GHC.Float import castWord32ToFloat  #57 (line in Coconut source)
from prelude.GHC.Float import double2Float  #57 (line in Coconut source)
from prelude.GHC.Records import getField  #64 (line in Coconut source)
from prelude.GHC.Records import hasField  #64 (line in Coconut source)
from prelude.GHC.Stack import callStack  #65 (line in Coconut source)
from prelude.GHC.Stack import getCallStack  #65 (line in Coconut source)
from prelude.GHC.Stack import prettyCallStack  #65 (line in Coconut source)
from prelude.GHC.Stack import popCallStack  #65 (line in Coconut source)
from prelude.GHC.Stack import emptyCallStack  #65 (line in Coconut source)
from prelude.GHC.Stack import CallStack  #65 (line in Coconut source)
from prelude.Numeric import log1p  #73 (line in Coconut source)
from prelude.Numeric import expm1  #73 (line in Coconut source)
from prelude.Numeric import log1pexp  #73 (line in Coconut source)
from prelude.Numeric import log1mexp  #73 (line in Coconut source)
from prelude.System.Environment import withProgName  #74 (line in Coconut source)
from prelude.System.Environment import getProgName  #74 (line in Coconut source)
from prelude.System.Environment import getExecutablePath  #74 (line in Coconut source)
from prelude.System.Mem.StableName import makeStableName  #75 (line in Coconut source)
from prelude.System.Mem.StableName import eqStableName  #75 (line in Coconut source)
from prelude.System.Mem.StableName import hashStableName  #75 (line in Coconut source)
from prelude.System.Mem.Weak import mkWeak  #76 (line in Coconut source)
from prelude.System.Mem.Weak import mkWeakPtr  #76 (line in Coconut source)
from prelude.System.Mem.Weak import deRefWeak  #76 (line in Coconut source)
from prelude.System.Mem.Weak import finalize  #76 (line in Coconut source)
from prelude.System.Mem.Weak import addFinalizer  #76 (line in Coconut source)
from prelude.Text.Printf import printfString  #77 (line in Coconut source)
from prelude.Text.Printf import FieldFormat  #77 (line in Coconut source)
from prelude.Text.Printf import formatArg  #77 (line in Coconut source)
from prelude.Text.Printf import vFmt  #77 (line in Coconut source)
from prelude.Text.Read.Lex import numberToFixed  #78 (line in Coconut source)
from prelude.Text.Read.Lex import numberToRangedRational  #78 (line in Coconut source)
from prelude.Text.Read.Lex import Number  #78 (line in Coconut source)
from prelude.tests.helpers import raised  #79 (line in Coconut source)


class Key():  #82 (line in Coconut source)
    """Something that can be referred to weakly."""  #83 (line in Coconut source)


def test_weak_pointers() -> None:  #86 (line in Coconut source)
    log = unIO(newIORef(0))  #87 (line in Coconut source)
    count_up = modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #88 (line in Coconut source)

    def use_key() -> T.Any:  #90 (line in Coconut source)
        key = Key()  #91 (line in Coconut source)
        ptr = unIO(mkWeakPtr(key, Just(count_up)))  #92 (line in Coconut source)
        value = unIO(mkWeak(key, "value"))  #93 (line in Coconut source)
        unIO(addFinalizer(key, count_up))  #94 (line in Coconut source)
        assert unIO(deRefWeak(ptr)) == Just(key)  #95 (line in Coconut source)
        assert unIO(deRefWeak(value)) == Just("value")  #96 (line in Coconut source)
        assert unIO(readIORef(log)) == 0  #97 (line in Coconut source)
        return (ptr, value)  #98 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(use_key, None, lambda: {"T": lambda: T})  #90 (line in Coconut source)


    ptr, value = use_key()  #100 (line in Coconut source)
    gc.collect()  #101 (line in Coconut source)
    assert unIO(deRefWeak(ptr)) == nothing == unIO(deRefWeak(value))  #102 (line in Coconut source)
    assert unIO(readIORef(log)) == 2  #103 (line in Coconut source)
    kept = Key()  #104 (line in Coconut source)
    early = unIO(mkWeakPtr(kept, Just(count_up)))  #105 (line in Coconut source)
    unIO((seqM)(finalize(early), finalize(early)))  #106 (line in Coconut source)
    assert unIO(readIORef(log)) == 3 and unIO(deRefWeak(early)) == nothing  #107 (line in Coconut source)
    mvar = unIO(newMVar(1))  #108 (line in Coconut source)
    assert unIO(deRefWeak(unIO(mkWeakMVar(mvar, count_up)))) == Just(mvar)  #109 (line in Coconut source)
    assert unIO(deRefWeak(unIO(mkWeakIORef(log, count_up)))) == Just(log)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_weak_pointers)  #86 (line in Coconut source)


def test_stable_names() -> None:  #113 (line in Coconut source)
    xs, ys = [1,], [1,]  #114 (line in Coconut source)
    names = [unIO(makeStableName(x)) for x in (xs, xs, ys)]  #115 (line in Coconut source)
    assert eqStableName(names[0], names[1]) and not eqStableName(names[0], names[2])  #116 (line in Coconut source)
    assert hashStableName(names[0]) == hashStableName(names[1])  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stable_names)  #113 (line in Coconut source)


def stack_here() -> CallStack:  #120 (line in Coconut source)
    stack = callStack()  #121 (line in Coconut source)
    return stack  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stack_here)  #120 (line in Coconut source)


def outer_call() -> CallStack:  #125 (line in Coconut source)
    stack = stack_here()  #126 (line in Coconut source)
    return stack  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outer_call)  #125 (line in Coconut source)


def test_call_stacks(capsys: T.Any) -> None:  #130 (line in Coconut source)
    stack = outer_call()  #131 (line in Coconut source)
    names = [name for name, _ in getCallStack(stack)]  #132 (line in Coconut source)
    assert names[:3] == ["stack_here", "outer_call", "test_call_stacks"]  #133 (line in Coconut source)
    loc = getCallStack(stack)[0][1]  #134 (line in Coconut source)
    assert loc.srcLocModule.endswith("test_ghc_modules") and loc.srcLocFile.endswith(  #135 (line in Coconut source)
        "test_ghc_modules.coco")  #136 (line in Coconut source)
    assert prettyCallStack(stack).splitlines()[0] == "CallStack (from HasCallStack):"  #138 (line in Coconut source)
    assert "  stack_here, called at " in prettyCallStack(stack)  #139 (line in Coconut source)
    assert len(getCallStack(popCallStack(stack))) == len(names) - 1  #140 (line in Coconut source)
    assert prettyCallStack(emptyCallStack) == ""  #141 (line in Coconut source)
    assert traceStack("here", 5) == 5  #142 (line in Coconut source)
    assert capsys.readouterr().err.startswith(  #143 (line in Coconut source)
        "here\nCallStack (from HasCallStack):\n  test_call_stacks, called at")  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_call_stacks)  #130 (line in Coconut source)


def test_threads() -> None:  #148 (line in Coconut source)
    @do  #149 (line in Coconut source)
    async def statuses() -> IO[T.List[T.Any]]:  #150 (line in Coconut source)
        mvar: MVar[int] = await newEmptyMVar  #151 (line in Coconut source)
        tid = await forkIO(takeMVar(mvar))  #152 (line in Coconut source)
        await labelThread(tid, "waiter")  #153 (line in Coconut source)
        label = await threadLabel(tid)  #154 (line in Coconut source)
        await IO(lambda: __import__("time").sleep(0.05))  #155 (line in Coconut source)
        blocked = await threadStatus(tid)  #156 (line in Coconut source)
        weak = await mkWeakThreadId(tid)  #157 (line in Coconut source)
        same = await deRefWeak(weak)  #158 (line in Coconut source)
        await putMVar(mvar, 1)  #159 (line in Coconut source)
        await waitThread(tid)  #160 (line in Coconut source)
        finished = await threadStatus(tid)  #161 (line in Coconut source)
        return IO.__pure__([label, blocked, same == Just(tid), finished])  #162 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(statuses, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #149 (line in Coconut source)


    assert unIO(statuses()) == [  #164 (line in Coconut source)
        Just("waiter"), ThreadBlocked(BlockedOnMVar()), True, ThreadFinished()]  #165 (line in Coconut source)
    r, w = os.pipe()  #167 (line in Coconut source)
    os.write(w, b"x")  #168 (line in Coconut source)
    assert unIO(threadWaitRead(r)) == ()  #169 (line in Coconut source)
    assert os.read(r, 1) == b"x"  #170 (line in Coconut source)
    # waiting for a file descriptor can be interrupted
    waiter = unIO(forkIO(threadWaitRead(r)))  #172 (line in Coconut source)
    unIO((seqM)(killThread(waiter), waitThread(waiter)))  #173 (line in Coconut source)
    os.close(r)  #174 (line in Coconut source)
    os.close(w)  #175 (line in Coconut source)
    assert unIO(getNumCapabilities) >= 1  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_threads)  #148 (line in Coconut source)


def test_exts_and_records() -> None:  #179 (line in Coconut source)
    assert the([1, 1, 1]) == 1  #180 (line in Coconut source)
    assert "non-identical" in str(raised(_coconut_implicit_lambda(lambda _=None: the([1, 2]))))  #181 (line in Coconut source)
    assert "empty list" in str(raised(_coconut_implicit_lambda(lambda _=None: the([]))))  #182 (line in Coconut source)
    assert sortWith((_coconut_minus), [1, 3, 2]) == [3, 2, 1]  #183 (line in Coconut source)
    assert groupWith((_coconut_complex_partial(_coconut.operator.mod, {1: 2}, 2, ())), [1, 2, 3, 4]) == [[2, 4], [1, 3]]  #184 (line in Coconut source)
    assert fromList(frozenset, [1, 1]) == frozenset([1,])  #185 (line in Coconut source)
    assert (  #186 (line in Coconut source)
        getField("x", Just(3)) == 3  #187 (line in Coconut source)
        and hasField("x", Just(3))  #188 (line in Coconut source)
        and not hasField("y", Just(3)))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exts_and_records)  #179 (line in Coconut source)


def test_numeric() -> None:  #193 (line in Coconut source)
    assert castDoubleToWord64(1.0) == 0x3FF0000000000000  #194 (line in Coconut source)
    assert castWord64ToDouble(castDoubleToWord64(math.pi)) == math.pi  #195 (line in Coconut source)
    assert castFloatToWord32(1.0) == 0x3F800000 and castWord32ToFloat(0x3F800000) == 1.0  #196 (line in Coconut source)
    assert double2Float(0.1) != 0.1 and abs(double2Float(0.1) - 0.1) < 1e-8  #197 (line in Coconut source)
    assert double2Float(1e300) == math.inf and double2Float(-1e300) == -math.inf  #198 (line in Coconut source)
    assert log1p(1e-20) == 1e-20 == expm1(1e-20)  #199 (line in Coconut source)
    assert log1pexp(1000) == 1000 and abs(log1pexp(0) - math.log(2)) < 1e-15  #200 (line in Coconut source)
    assert abs(log1mexp(-1e-20) - math.log(1e-20)) < 1e-9 and log1mexp(-1000) == 0  #201 (line in Coconut source)
    assert bitReverse8(0b00010011) == 0b11001000 and type(bitReverse8(1)) is Word8  #202 (line in Coconut source)
    assert bitReverse32(1) == 1 << 31  #203 (line in Coconut source)
    assert Int(2**63 - 1) + 1 == -(2**63)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_numeric)  #193 (line in Coconut source)


def test_lists() -> None:  #207 (line in Coconut source)
    assert L.compareLength([1, 2], 2) == eq  #208 (line in Coconut source)
    assert L.compareLength(count(), 5) == gt  #209 (line in Coconut source)
    assert L.compareLength([], 1) == lt and L.compareLength([], -1) == gt  #210 (line in Coconut source)
    assert L.inits1([1, 2]) == [NE.fromList([1,]), NE.fromList([1, 2])]  #211 (line in Coconut source)
    assert L.tails1([1, 2]) == [NE.fromList([1, 2]), NE.fromList([2,])]  #212 (line in Coconut source)
    assert NE.compareLength(NE.fromList([1, 2]), 3) == lt  #213 (line in Coconut source)
    assert nubOrd([2, 1, 2]) == [2, 1] and nubOrdOn((_coconut_complex_partial(_coconut.operator.mod, {1: 3}, 2, ())), [1, 4, 2]) == [1, 2]  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lists)  #207 (line in Coconut source)


def test_types() -> None:  #217 (line in Coconut source)
    assert castWith(Refl(), 1) == 1  #218 (line in Coconut source)
    assert equality(typeRep(int), typeRep(int)) == Just(Refl())  #219 (line in Coconut source)
    assert equality(typeRep(int), typeRep(str)) == nothing  #220 (line in Coconut source)
    to_sums = Coercion(T.List[int], T.List[Sum[int]])  #221 (line in Coconut source)
    assert coerceWith(to_sums, [1, 2]) == [Sum(1), Sum(2)]  #222 (line in Coconut source)
    assert coerceWith(sym(to_sums), [Sum(1),]) == [1,]  #223 (line in Coconut source)
    assert gcast(int, int, [1,]) == Just([1,]) and gcast(int, str, [1,]) == nothing  #224 (line in Coconut source)
    assert show(mkFunTy(typeRep(int), typeRep(str))) == "Integer -> [Char]"  #225 (line in Coconut source)
    assert tyConPackage(typeRepTyCon(typeRep(Just))) == "prelude"  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types)  #217 (line in Coconut source)


def test_small_things() -> None:  #229 (line in Coconut source)
    assert show(Just(MkSolo(1))) == "Just (MkSolo 1)" and getSolo(MkSolo(1)) == 1  #230 (line in Coconut source)
    assert fromString("ab") == "ab" and fromString("ab", bytes) == b"ab"  #231 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: fromString("ab", int))), TypeError)  #232 (line in Coconut source)
    assert stimesIdempotentMonoid(0, Any(True)) == Any(False)  #233 (line in Coconut source)
    assert stimesIdempotentMonoid(3, Any(True)) == Any(True)  #234 (line in Coconut source)
    assert runST(fixST(lambda xs: IO.__pure__(5))) == 5  #235 (line in Coconut source)
    assert runST(strictToLazyST(unsafeIOToST(IO.__pure__(1)))) == 1  #236 (line in Coconut source)
    assert runWriter(tell("log"))[1] == "log"  #237 (line in Coconut source)
    assert unIO(withProgName("prog", getProgName)) == "prog" != unIO(getProgName)  #238 (line in Coconut source)
    assert unIO(getExecutablePath) == sys.executable  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_small_things)  #229 (line in Coconut source)


def test_blank_environment(monkeypatch: T.Any) -> None:  #242 (line in Coconut source)
    monkeypatch.delenv("PRELUDE_TEST", raising=False)  #243 (line in Coconut source)
    assert unIO(Blank.getEnv("PRELUDE_TEST")) == nothing  #244 (line in Coconut source)
    assert unIO(Blank.getEnvDefault("PRELUDE_TEST", "d")) == "d"  #245 (line in Coconut source)
    unIO(Blank.setEnv("PRELUDE_TEST", "", True))  #246 (line in Coconut source)
    assert unIO(Blank.getEnv("PRELUDE_TEST")) == Just("")  #247 (line in Coconut source)
    unIO(Blank.setEnv("PRELUDE_TEST", "new", False))  #248 (line in Coconut source)
    assert unIO(Blank.getEnv("PRELUDE_TEST")) == Just("")  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blank_environment)  #242 (line in Coconut source)


def test_wrapped_applicatives() -> None:  #252 (line in Coconut source)
    wrapped = liftA2((_coconut.operator.add), WrappedMonad(Just(1)), WrappedMonad(Just(2)))  #253 (line in Coconut source)
    assert wrapped.unwrapMonad == Just(3)  #254 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), WrappedMonad([1, 2])).unwrapMonad == [2, 3]  #255 (line in Coconut source)
    both = liftA2((_coconut_comma_op), WrappedArrow((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), WrappedArrow((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))  #256 (line in Coconut source)
    assert both.unwrapArrow(5) == (6, 10)  #257 (line in Coconut source)
    @_coconut_tco  #258 (line in Coconut source)
    def _coconut_lambda_0(x: int):  #258 (line in Coconut source)
        if x > 0:  #258 (line in Coconut source)
            return _coconut_tail_call_of(Just)(x)  #258 (line in Coconut source)
        return nothing  #258 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int})  #258 (line in Coconut source)



    safe = Kleisli(_coconut_lambda_0)  #258 (line in Coconut source)
    assert (  #259 (line in Coconut source)
        liftA2((_coconut.operator.add), WrappedArrow(safe), WrappedArrow(safe)).unwrapArrow.runKleisli(2)  #260 (line in Coconut source)
        == Just(4))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wrapped_applicatives)  #252 (line in Coconut source)


class Money(_coconut.NamedTuple("Money", [("cents", 'int')])):  #265 (line in Coconut source)
    __slots__ = ()  #265 (line in Coconut source)
    _coconut_is_data = True  #265 (line in Coconut source)
    __match_args__ = ('cents',)  #265 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #265 (line in Coconut source)
    def __eq__(self, other):  #265 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #265 (line in Coconut source)
    def __hash__(self):  #265 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #265 (line in Coconut source)
    if not TYPE_CHECKING:  #265 (line in Coconut source)
        cents: int  #265 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #265 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #265 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #265 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #265 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #265 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cents,) = _coconut.data_field_getters(1)  #265 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #265 (line in Coconut source)

    @_coconut_tco  #266 (line in Coconut source)
    def __formatArg__(self, fmt: FieldFormat) -> str:  #266 (line in Coconut source)
        return _coconut_tail_call_of(formatArg)(  #266 (line in Coconut source)
            f"${self.cents / 100:.2f}", vFmt("s", fmt))  #267 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cents',))  #266 (line in Coconut source)

def test_printf_and_lexing(caplog: T.Any) -> None:  #271 (line in Coconut source)
    assert printfString("[%8v|%-8v]", Money(250), Money(5)) == "[   $2.50|$0.05   ]"  #272 (line in Coconut source)
    assert formatArg(5, FieldFormat(Just(4), nothing, "0", "d")) == "0005"  #273 (line in Coconut source)
    assert numberToFixed(3, Number(12.5)) == Just((12, 500))  #274 (line in Coconut source)
    assert (  #275 (line in Coconut source)
        numberToFixed(2, Number(7)) == Just((7, 0))  #276 (line in Coconut source)
        and numberToFixed(0, Number(7.5)) == Just((7, 0)))  #277 (line in Coconut source)
    assert numberToFixed(2, Number(1e30)) == nothing  #279 (line in Coconut source)
    assert numberToRangedRational((-5, 5), Number(1e30)) == nothing  #280 (line in Coconut source)
    assert numberToRangedRational((-5, 5), Number(0.5)) == Just(1 / 2)  #281 (line in Coconut source)
    with caplog.at_level(logging.DEBUG, logger="prelude.eventlog"):  #282 (line in Coconut source)
        assert traceEvent("event", 1) == 1  #283 (line in Coconut source)
    assert caplog.messages == ["event",]  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_printf_and_lexing)  #271 (line in Coconut source)


def test_show_functions() -> None:  #287 (line in Coconut source)
    from prelude.base.instances import _instances  #288 (line in Coconut source)
    before = dict(_instances)  #289 (line in Coconut source)
    try:  #290 (line in Coconut source)
        import prelude.Text.Show.Functions  # NOQA (imported for its instance)  #291 (line in Coconut source)
        assert show([(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), len]) == "[<function>,<function>]"  #292 (line in Coconut source)
    finally:  #293 (line in Coconut source)
        _instances.clear()  # NOQA (so that other tests don't see the instance)  #294 (line in Coconut source)
        _instances.update(before)  # NOQA (so that other tests don't see the instance)  #295 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show_functions)  #287 (line in Coconut source)
