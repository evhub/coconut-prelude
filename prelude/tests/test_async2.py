#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbf82827

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_async2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the rest of the async package."""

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



from prelude import Left  #3 (line in Coconut source)
from prelude import Right  #3 (line in Coconut source)
from prelude import Unit  #3 (line in Coconut source)
from prelude import IO  #3 (line in Coconut source)
from prelude import pure  #3 (line in Coconut source)
from prelude import bind  #3 (line in Coconut source)
from prelude import seqM  #3 (line in Coconut source)
from prelude import ap  #3 (line in Coconut source)
from prelude import lt  #3 (line in Coconut source)
from prelude import eq  #3 (line in Coconut source)
from prelude.Data.Either import isLeft  #4 (line in Coconut source)
from prelude.base.io import unIO  #5 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #6 (line in Coconut source)
from prelude.Control.Concurrent.Async import Async  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import AsyncCancelled  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import ConcurrentlyE  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import ExceptionInLinkedThread  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import asyncOn  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import asyncBound  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import asyncWithUnmask  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancel  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancelMany  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import compareAsyncs  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import concurrentlyE  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import link2  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import linkOnly  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitAnyCatchCancel  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitCatch  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitEitherCancel  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitEitherCatchCancel  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #7 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsyncWithUnmask  #7 (line in Coconut source)
from prelude.Control.Exception import mask_  #30 (line in Coconut source)
from prelude.Control.Exception import throwIO  #30 (line in Coconut source)
from prelude.Control.Exception import try_  #30 (line in Coconut source)

forever_: IO[Unit] = threadDelay(10**8)  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def _failing(msg: str) -> IO[Unit]:  #35 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(ValueError(msg))  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failing)  #35 (line in Coconut source)


def _outcome(a: Async[Unit]) -> type:  #38 (line in Coconut source)
    return type(unIO(waitCatch(a)).x)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outcome)  #38 (line in Coconut source)


def test_cancelling() -> None:  #41 (line in Coconut source)
    asyncs = [unIO(async_(forever_)) for _ in range(3)]  #42 (line in Coconut source)
    unIO(cancelMany(asyncs))  #43 (line in Coconut source)
    assert [_outcome(a) for a in asyncs] == [AsyncCancelled,] * 3  #44 (line in Coconut source)

    slow, quick = unIO(async_(forever_)), unIO(async_(pure(())))  #46 (line in Coconut source)
    assert unIO(waitEitherCancel(slow, quick)) == Right(())  #47 (line in Coconut source)
    assert _outcome(slow) is AsyncCancelled  #48 (line in Coconut source)

    other, failing = unIO(async_(forever_)), unIO(async_(_failing("no")))  #50 (line in Coconut source)
    first, result = unIO(waitAnyCatchCancel([other, failing]))  #51 (line in Coconut source)
    assert first == failing, TYPE_CHECKING or _coconut_assert_msg('first == failing', 'first', first, 'failing', failing)  #52 (line in Coconut source)
    assert isLeft(result)  #53 (line in Coconut source)
    assert _outcome(other) is AsyncCancelled  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cancelling)  #41 (line in Coconut source)


def test_wait_either_catch_cancel() -> None:  #57 (line in Coconut source)
    slow, failing = unIO(async_(forever_)), unIO(async_(_failing("no")))  #58 (line in Coconut source)
    result = unIO(waitEitherCatchCancel(slow, failing))  #59 (line in Coconut source)
    assert (isinstance)(result, Right)  #60 (line in Coconut source)
    assert isLeft(result.x)  #61 (line in Coconut source)
    assert _outcome(slow) is AsyncCancelled  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wait_either_catch_cancel)  #57 (line in Coconut source)


def test_starting() -> None:  #65 (line in Coconut source)
    assert unIO((bind)(asyncOn(0, pure(1)), wait)) == 1  #66 (line in Coconut source)
    assert unIO((bind)(asyncBound(pure(2)), wait)) == 2  #67 (line in Coconut source)
    a = unIO(mask_(asyncWithUnmask(lambda unmask: unmask(forever_))))  #68 (line in Coconut source)
    unIO(cancel(a))  #69 (line in Coconut source)
    assert _outcome(a) is AsyncCancelled  #70 (line in Coconut source)
    assert unIO(withAsyncWithUnmask((lambda unmask: unmask(IO(lambda: 3))), wait)) == 3  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_starting)  #65 (line in Coconut source)


def test_linking() -> None:  #74 (line in Coconut source)
    a = unIO(async_(forever_))  #75 (line in Coconut source)
    b = unIO(async_((seqM)(threadDelay(1000), _failing("linked"))))  #76 (line in Coconut source)
    unIO(link2(a, b))  #77 (line in Coconut source)
    assert _outcome(a) is ExceptionInLinkedThread  #78 (line in Coconut source)

    ignored = (bind)(async_(_failing("ignored")),  #80 (line in Coconut source)
        (lambda c: linkOnly(lambda exc: not ((isinstance)(exc, ValueError)), c)))  #81 (line in Coconut source)
    assert unIO((seqM)((seqM)(ignored, threadDelay(20000)), pure("ok"))) == "ok"  #83 (line in Coconut source)
    noticed = withAsync(  #84 (line in Coconut source)
        _failing("noticed"), lambda c: (seqM)(linkOnly(const(True), c), forever_))  #85 (line in Coconut source)
    assert isLeft(unIO(try_(noticed, ExceptionInLinkedThread)))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_linking)  #74 (line in Coconut source)


def test_comparing() -> None:  #90 (line in Coconut source)
    a, b = unIO(async_(pure(1))), unIO(async_(pure(2)))  #91 (line in Coconut source)
    assert compareAsyncs(a, a) == eq  #92 (line in Coconut source)
    assert (compareAsyncs(a, b) == lt) != (compareAsyncs(b, a) == lt)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_comparing)  #90 (line in Coconut source)


def test_concurrentlyE() -> None:  #96 (line in Coconut source)
    assert unIO(concurrentlyE(IO(lambda: Right(1)), IO(lambda: Right("a")))) == Right(  #97 (line in Coconut source)
        (1, "a"))  #98 (line in Coconut source)
    assert (  #100 (line in Coconut source)
        unIO(concurrentlyE((seqM)(forever_, pure(Right(1))), IO(lambda: Left("stop"))))  #101 (line in Coconut source)
        == Left("stop"))  #102 (line in Coconut source)
    both = ConcurrentlyE(IO(lambda: Right((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))))  #104 (line in Coconut source)
    assert unIO(((ap)(both, ConcurrentlyE(IO(lambda: Right(1))))).runConcurrentlyE) == Right(  #105 (line in Coconut source)
        2)  #106 (line in Coconut source)
    assert unIO(((ap)(both, ConcurrentlyE(IO(lambda: Left("e"))))).runConcurrentlyE) == Left(  #108 (line in Coconut source)
        "e")  #109 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_concurrentlyE)  #96 (line in Coconut source)
