#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe5090b6a

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/tests/test_async2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the rest of the async package."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude import do  #5 (line in Coconut source)
from prelude import Left  #5 (line in Coconut source)
from prelude import Right  #5 (line in Coconut source)
from prelude import Unit  #5 (line in Coconut source)
from prelude import IO  #5 (line in Coconut source)
from prelude import pure  #5 (line in Coconut source)
from prelude import bind  #5 (line in Coconut source)
from prelude import seqM  #5 (line in Coconut source)
from prelude import ap  #5 (line in Coconut source)
from prelude import lt  #5 (line in Coconut source)
from prelude import eq  #5 (line in Coconut source)
from prelude.Data.Either import isLeft  #6 (line in Coconut source)
from prelude.base.io import unIO  #7 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #8 (line in Coconut source)
from prelude.Control.Concurrent.Async import Async  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import AsyncCancelled  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import ConcurrentlyE  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import ExceptionInLinkedThread  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import asyncOn  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import asyncBound  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import asyncWithUnmask  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancel  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancelMany  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import compareAsyncs  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import concurrentlyE  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import link2  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import linkOnly  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitAny  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitAnyCatch  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitAnyCatchCancel  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitCatch  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitEitherCancel  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitEitherCatchCancel  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsyncWithUnmask  #9 (line in Coconut source)
from prelude.Control.Exception import mask_  #34 (line in Coconut source)
from prelude.Control.Exception import throwIO  #34 (line in Coconut source)
from prelude.Control.Exception import try_  #34 (line in Coconut source)

forever_: IO[Unit] = threadDelay(10**8)  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def _failing(msg: str) -> IO[Unit]:  #39 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(ValueError(msg))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failing)  #39 (line in Coconut source)


def _outcome(a: Async[Unit]) -> type:  #42 (line in Coconut source)
    return type(unIO(waitCatch(a)).x)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outcome)  #42 (line in Coconut source)


def test_cancelling() -> None:  #45 (line in Coconut source)
    asyncs = [unIO(async_(forever_)) for _ in range(3)]  #46 (line in Coconut source)
    unIO(cancelMany(asyncs))  #47 (line in Coconut source)
    assert [_outcome(a) for a in asyncs] == [AsyncCancelled,] * 3  #48 (line in Coconut source)

    slow, quick = unIO(async_(forever_)), unIO(async_(pure(())))  #50 (line in Coconut source)
    assert unIO(waitEitherCancel(slow, quick)) == Right(())  #51 (line in Coconut source)
    assert _outcome(slow) is AsyncCancelled  #52 (line in Coconut source)

    other, failing = unIO(async_(forever_)), unIO(async_(_failing("no")))  #54 (line in Coconut source)
    first, result = unIO(waitAnyCatchCancel([other, failing]))  #55 (line in Coconut source)
    assert first == failing, TYPE_CHECKING or _coconut_assert_msg('first == failing', 'first', first, 'failing', failing)  #56 (line in Coconut source)
    assert isLeft(result)  #57 (line in Coconut source)
    assert _outcome(other) is AsyncCancelled  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cancelling)  #45 (line in Coconut source)


def test_wait_either_catch_cancel() -> None:  #61 (line in Coconut source)
    slow, failing = unIO(async_(forever_)), unIO(async_(_failing("no")))  #62 (line in Coconut source)
    result = unIO(waitEitherCatchCancel(slow, failing))  #63 (line in Coconut source)
    assert (isinstance)(result, Right)  #64 (line in Coconut source)
    assert isLeft(result.x)  #65 (line in Coconut source)
    assert _outcome(slow) is AsyncCancelled  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wait_either_catch_cancel)  #61 (line in Coconut source)


def test_starting() -> None:  #69 (line in Coconut source)
    assert unIO((bind)(asyncOn(0, pure(1)), wait)) == 1  #70 (line in Coconut source)
    assert unIO((bind)(asyncBound(pure(2)), wait)) == 2  #71 (line in Coconut source)
    a = unIO(mask_(asyncWithUnmask(lambda unmask: unmask(forever_))))  #72 (line in Coconut source)
    unIO(cancel(a))  #73 (line in Coconut source)
    assert _outcome(a) is AsyncCancelled  #74 (line in Coconut source)
    assert unIO(withAsyncWithUnmask((lambda unmask: unmask(IO(lambda: 3))), wait)) == 3  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_starting)  #69 (line in Coconut source)


def test_linking() -> None:  #78 (line in Coconut source)
    a = unIO(async_(forever_))  #79 (line in Coconut source)
    b = unIO(async_((seqM)(threadDelay(1000), _failing("linked"))))  #80 (line in Coconut source)
    unIO(link2(a, b))  #81 (line in Coconut source)
    assert _outcome(a) is ExceptionInLinkedThread  #82 (line in Coconut source)

    ignored = (bind)(async_(_failing("ignored")),  #84 (line in Coconut source)
        (lambda c: linkOnly(lambda exc: not ((_coconut.isinstance)(exc, ValueError)), c)))  #85 (line in Coconut source)
    assert unIO((seqM)((seqM)(ignored, threadDelay(20000)), pure("ok"))) == "ok"  #87 (line in Coconut source)
    noticed = withAsync(  #88 (line in Coconut source)
        _failing("noticed"), lambda c: (seqM)(linkOnly(const(True), c), forever_))  #89 (line in Coconut source)
    assert isLeft(unIO(try_(noticed, ExceptionInLinkedThread)))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_linking)  #78 (line in Coconut source)


def test_comparing() -> None:  #94 (line in Coconut source)
    a, b = unIO(async_(pure(1))), unIO(async_(pure(2)))  #95 (line in Coconut source)
    assert compareAsyncs(a, a) == eq  #96 (line in Coconut source)
    assert (compareAsyncs(a, b) == lt) != (compareAsyncs(b, a) == lt)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_comparing)  #94 (line in Coconut source)


def test_concurrentlyE() -> None:  #100 (line in Coconut source)
    assert unIO(concurrentlyE(IO(lambda: Right(1)), IO(lambda: Right("a")))) == Right(  #101 (line in Coconut source)
        (1, "a"))  #102 (line in Coconut source)
    assert (  #104 (line in Coconut source)
        unIO(concurrentlyE((seqM)(forever_, pure(Right(1))), IO(lambda: Left("stop"))))  #105 (line in Coconut source)
        == Left("stop"))  #106 (line in Coconut source)
    both = ConcurrentlyE(IO(lambda: Right((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))))  #108 (line in Coconut source)
    assert unIO(((ap)(both, ConcurrentlyE(IO(lambda: Right(1))))).runConcurrentlyE) == Right(  #109 (line in Coconut source)
        2)  #110 (line in Coconut source)
    assert unIO(((ap)(both, ConcurrentlyE(IO(lambda: Left("e"))))).runConcurrentlyE) == Left(  #112 (line in Coconut source)
        "e")  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_concurrentlyE)  #100 (line in Coconut source)


def test_waitAny_tells_which_one() -> None:  #117 (line in Coconut source)
    @do  #118 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #119 (line in Coconut source)
    async def go() -> IO[T.Any]:  #119 (line in Coconut source)
        quick = await async_(IO.__pure__(1))  #120 (line in Coconut source)
        slow = await async_(threadDelay(60 * 10**6).__fmap__(lambda _: 2))  #121 (line in Coconut source)
        first = await waitAny([quick, slow])  #122 (line in Coconut source)
        caught = await waitAnyCatch([quick, slow])  #123 (line in Coconut source)
        await cancel(slow)  #124 (line in Coconut source)
        return IO.__pure__((first[0] is quick, first[1], caught[0] is quick))  #125 (line in Coconut source)


    assert unIO(go()) == (True, 1, True)  #127 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_waitAny_tells_which_one)  #117 (line in Coconut source)
