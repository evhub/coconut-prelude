#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4e6f3038

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_pool.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Pool, from the resource-pool package's own."""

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



import threading  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude import IO  #8 (line in Coconut source)
from prelude import Just  #8 (line in Coconut source)
from prelude import Left  #8 (line in Coconut source)
from prelude import Unit  #8 (line in Coconut source)
from prelude import mapM_  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import pure  #8 (line in Coconut source)
from prelude import unIO  #8 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #9 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #11 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #11 (line in Coconut source)
from prelude.Control.Concurrent.Async import mapConcurrently_  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #13 (line in Coconut source)
from prelude.Control.Exception import throwIO  #14 (line in Coconut source)
from prelude.Control.Exception import try_  #14 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #15 (line in Coconut source)
from prelude.Control.Monad import when  #15 (line in Coconut source)
from prelude.Data.IORef import IORef  #16 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef_  #16 (line in Coconut source)
from prelude.Data.IORef import newIORef  #16 (line in Coconut source)
from prelude.Data.IORef import readIORef  #16 (line in Coconut source)
from prelude.Data.Pool import Pool  #17 (line in Coconut source)
from prelude.Data.Pool import createPool  #17 (line in Coconut source)
from prelude.Data.Pool import defaultPoolConfig  #17 (line in Coconut source)
from prelude.Data.Pool import destroyAllResources  #17 (line in Coconut source)
from prelude.Data.Pool import destroyResource  #17 (line in Coconut source)
from prelude.Data.Pool import newPool  #17 (line in Coconut source)
from prelude.Data.Pool import putResource  #17 (line in Coconut source)
from prelude.Data.Pool import setNumStripes  #17 (line in Coconut source)
from prelude.Data.Pool import setPoolLabel  #17 (line in Coconut source)
from prelude.Data.Pool import takeResource  #17 (line in Coconut source)
from prelude.Data.Pool import tryTakeResource  #17 (line in Coconut source)
from prelude.Data.Pool import tryWithResource  #17 (line in Coconut source)
from prelude.Data.Pool import withResource  #17 (line in Coconut source)
from prelude.Data.Pool.Internal import PoolConfig  #32 (line in Coconut source)
from prelude.Data.Pool.Internal import Stripe  #32 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #33 (line in Coconut source)
from prelude.System.Timeout import timeout  #34 (line in Coconut source)
import prelude.Data.Pool.Introspection as I  #35 (line in Coconut source)


class Boom(Exception):  #38 (line in Coconut source)
    """What goes wrong in these tests."""  #39 (line in Coconut source)


class Counted(_coconut.NamedTuple("Counted", [("pool", 'Pool[int]'), ("createdCount", 'IORef[int]'), ("freedCount", 'IORef[int]')])):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('pool', 'createdCount', 'freedCount')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        pool: Pool[int]  #42 (line in Coconut source)
        createdCount: IORef[int]  #42 (line in Coconut source)
        freedCount: IORef[int]  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pool, createdCount, freedCount,) = _coconut.data_field_getters(3)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pool', 'createdCount', 'freedCount'))  #42 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def next_from(counter: IORef[int]) -> IO[int]:  #45 (line in Coconut source)
    return _coconut_tail_call_of(atomicModifyIORef_)(  #45 (line in Coconut source)
        counter, lambda n: (n + 1, n + 1))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_from)  #45 (line in Coconut source)


@do  #50 (line in Coconut source)
async def mk_pool(  #51 (line in Coconut source)
    most: int,  #52 (line in Coconut source)
    ttl: float=100,  #53 (line in Coconut source)
    adjust: _coconut.typing.Callable[[PoolConfig[int]], PoolConfig[int]]=ident  #54 (line in Coconut source)
    ) -> IO[Counted]:  #55 (line in Coconut source)
    created = await newIORef(0)  #56 (line in Coconut source)
    freed = await newIORef(0)  #57 (line in Coconut source)
    pool = await newPool(  #58 (line in Coconut source)
        adjust(defaultPoolConfig(next_from(created), lambda _: next_from(freed), ttl, most)))  #59 (line in Coconut source)
    return pure(Counted(pool, created, freed))  #61 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(mk_pool)  #50 (line in Coconut source)


def stripes(pool: Pool[T.Any]) -> _coconut.typing.Sequence[Stripe[T.Any]]:  #64 (line in Coconut source)
    return [unIO(readTVarIO(local.stripeVar)) for local in pool.localPools]  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripes)  #64 (line in Coconut source)


def wait_until(ready: _coconut.typing.Callable[[], bool], tries: int=1000) -> None:  #69 (line in Coconut source)
    assert tries, "timed out"  #70 (line in Coconut source)
    if not ready():  #71 (line in Coconut source)
        unIO(threadDelay(5000))  #72 (line in Coconut source)
        wait_until(ready, tries - 1)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wait_until)  #69 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def give_back(taken: (_coconut.typing.Tuple[int, T.Any])) -> IO[Unit]:  #76 (line in Coconut source)
    return _coconut_tail_call_of(putResource)(taken[1], taken[0])  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(give_back)  #76 (line in Coconut source)


def is_queued(pool: Pool[T.Any]) -> bool:  #79 (line in Coconut source)
    return any(  #79 (line in Coconut source)
        (len(stripe.queue) > 0 for stripe in stripes(pool)))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_queued)  #79 (line in Coconut source)


@pytest.mark.parametrize(  #84 (line in Coconut source)
    "ttl, most, num",  #85 (line in Coconut source)
    [(0.4, 1, 1), (float("nan"), 1, 1), (100, 0, 1), (100, 1, 0), (100, 2, 4)])  #86 (line in Coconut source)
def test_config(ttl: float, most: int, num: int) -> None:  #88 (line in Coconut source)
    config = (setNumStripes)(  #89 (line in Coconut source)
        Just(num),  #90 (line in Coconut source)
        defaultPoolConfig(pure(()), lambda _: pure(()), ttl, most))  #89 (line in Coconut source)
    with pytest.raises(ValueError):  #92 (line in Coconut source)
        unIO(newPool(config))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_config)  #84 (line in Coconut source)


def test_reuse() -> None:  #96 (line in Coconut source)
    tp = unIO(mk_pool(5))  #97 (line in Coconut source)
    assert unIO(withResource(tp.pool, pure)) == unIO(withResource(tp.pool, pure)) == 1  #98 (line in Coconut source)
    assert unIO(readIORef(tp.createdCount)) == 1  #99 (line in Coconut source)
    first, local = unIO(takeResource(tp.pool))  #100 (line in Coconut source)
    second, _ = unIO(takeResource(tp.pool))  #101 (line in Coconut source)
    assert first != second, TYPE_CHECKING or _coconut_assert_msg('first != second', 'first', first, 'second', second)  #102 (line in Coconut source)
    unIO(putResource(local, first))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reuse)  #96 (line in Coconut source)


def test_exhausted() -> None:  #106 (line in Coconut source)
    tp = unIO(mk_pool(1))  #107 (line in Coconut source)
    x, local = unIO(takeResource(tp.pool))  #108 (line in Coconut source)
    assert unIO(tryTakeResource(tp.pool)) == nothing  #109 (line in Coconut source)
    assert unIO(tryWithResource(tp.pool, pure)) == nothing  #110 (line in Coconut source)
    unIO(putResource(local, x))  #111 (line in Coconut source)
    assert unIO(tryWithResource(tp.pool, pure)) == Just(x)  #112 (line in Coconut source)
    assert unIO(tryTakeResource(tp.pool)) == Just((x, local))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exhausted)  #106 (line in Coconut source)


def test_destroying() -> None:  #116 (line in Coconut source)
    tp = unIO(mk_pool(5))  #117 (line in Coconut source)
    with pytest.raises(Boom):  #118 (line in Coconut source)
        unIO(withResource(tp.pool, lambda _: throwIO(Boom())))  #119 (line in Coconut source)
    assert unIO(readIORef(tp.freedCount)) == 1  #120 (line in Coconut source)
    x, local = unIO(takeResource(tp.pool))  #121 (line in Coconut source)
    assert x == 2, TYPE_CHECKING or _coconut_assert_msg('x == 2', 'x', x)  #122 (line in Coconut source)
    unIO(destroyResource(tp.pool, local, x))  #123 (line in Coconut source)
    assert unIO(readIORef(tp.freedCount)) == 2  #124 (line in Coconut source)

    taken = [unIO(takeResource(tp.pool)) for _ in range(3)]  #126 (line in Coconut source)
    unIO(mapM_(give_back, taken))  #127 (line in Coconut source)
    unIO(destroyAllResources(tp.pool))  #128 (line in Coconut source)
    assert unIO(readIORef(tp.freedCount)) == 5  #129 (line in Coconut source)
    assert unIO(withResource(tp.pool, pure)) == 6  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_destroying)  #116 (line in Coconut source)


def test_freeing_fails() -> None:  #133 (line in Coconut source)
    freed = unIO(newIORef(0))  #134 (line in Coconut source)
    pool = unIO(  #135 (line in Coconut source)
        newPool(  #136 (line in Coconut source)
            defaultPoolConfig(pure(0), lambda _: (_coconut_op_U3e_U3e_U3e)(next_from(freed), throwIO(Boom())), 100, 3)))  #137 (line in Coconut source)
    taken = [unIO(takeResource(pool)) for _ in range(3)]  #140 (line in Coconut source)
    unIO(mapM_(give_back, taken))  #141 (line in Coconut source)
    unIO(destroyAllResources(pool))  #142 (line in Coconut source)
    assert unIO(readIORef(freed)) == 3  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_freeing_fails)  #133 (line in Coconut source)


def test_stripes() -> None:  #146 (line in Coconut source)
    tp = unIO(mk_pool(5, adjust=_coconut_partial(setNumStripes, Just(2))))  #147 (line in Coconut source)
    assert sorted((stripe.available for stripe in stripes(tp.pool))) == [2, 3]  #148 (line in Coconut source)
    assert (  #149 (line in Coconut source)
        sum(  #150 (line in Coconut source)
            (stripe.available  #151 (line in Coconut source)
            for stripe in stripes(unIO(createPool(pure(0), lambda _: pure(()), 2, 1, 3)))))  #152 (line in Coconut source)
        == 6)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stripes)  #146 (line in Coconut source)


def test_collecting() -> None:  #158 (line in Coconut source)
    tp = unIO(mk_pool(5, 0.5))  #159 (line in Coconut source)
    freed = lambda: unIO(readIORef(tp.freedCount))  #160 (line in Coconut source)
    unIO(withResource(tp.pool, pure))  #161 (line in Coconut source)
    assert freed() == 0  #162 (line in Coconut source)
    wait_until(lambda: freed() == 1)  #163 (line in Coconut source)
    # it goes on after the cache is empty, and for what isn't old enough the first time
    first, local = unIO(takeResource(tp.pool))  #165 (line in Coconut source)
    second, other = unIO(takeResource(tp.pool))  #166 (line in Coconut source)
    unIO(putResource(local, first))  #167 (line in Coconut source)
    unIO(threadDelay(300000))  #168 (line in Coconut source)
    unIO(putResource(other, second))  #169 (line in Coconut source)
    wait_until(lambda: freed() == 2)  #170 (line in Coconut source)
    wait_until(lambda: freed() == 3)  #171 (line in Coconut source)
    assert stripes(tp.pool) == [Stripe(5, (), ()),]  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_collecting)  #158 (line in Coconut source)


def test_one_collector() -> None:  #175 (line in Coconut source)
    label = "one collector"  #176 (line in Coconut source)
    pool: Pool[int] = unIO(  #177 (line in Coconut source)
        newPool(setPoolLabel(label, defaultPoolConfig(pure(0), pure, 60, 3))))  #178 (line in Coconut source)
    collectors = lambda: [  #180 (line in Coconut source)
        thread for thread in threading.enumerate() if label in thread.name]  #181 (line in Coconut source)
    unIO(replicateM_(10, withResource(pool, pure)))  #183 (line in Coconut source)
    assert len(collectors()) == 1  #184 (line in Coconut source)
    unIO(destroyAllResources(pool))  #185 (line in Coconut source)
    wait_until(lambda: not collectors())  #186 (line in Coconut source)
    # it starts again with the next one
    unIO(withResource(pool, pure))  #188 (line in Coconut source)
    assert len(collectors()) == 1  #189 (line in Coconut source)
    unIO(destroyAllResources(pool))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_one_collector)  #175 (line in Coconut source)


def test_most() -> None:  #193 (line in Coconut source)
    tp = unIO(mk_pool(3))  #194 (line in Coconut source)
    unIO(  #195 (line in Coconut source)
        mapConcurrently_(  #196 (line in Coconut source)
            lambda _: replicateM_(10, withResource(tp.pool, lambda _: threadDelay(1000))),  #197 (line in Coconut source)
            range(20)))  #198 (line in Coconut source)
    assert unIO(readIORef(tp.createdCount)) <= 3  #201 (line in Coconut source)
    assert [stripe.available for stripe in stripes(tp.pool)] == [3,]  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_most)  #193 (line in Coconut source)


def test_waking() -> None:  #205 (line in Coconut source)
    tp = unIO(mk_pool(1))  #206 (line in Coconut source)
    x, local = unIO(takeResource(tp.pool))  #207 (line in Coconut source)
    done = unIO(newEmptyMVar)  #208 (line in Coconut source)
    unIO(forkIO((_coconut_op_U3e_U3e_U3e_U3d)(withResource(tp.pool, pure), _coconut_partial(putMVar, done))))  #209 (line in Coconut source)
    wait_until(lambda: is_queued(tp.pool))  #210 (line in Coconut source)
    unIO(putResource(local, x))  #211 (line in Coconut source)
    assert unIO(timeout(5000000, takeMVar(done))) == Just(x)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_waking)  #205 (line in Coconut source)


def test_giving_up() -> None:  #215 (line in Coconut source)
    # a thread that stops waiting is passed over
    tp = unIO(mk_pool(1))  #217 (line in Coconut source)
    x, local = unIO(takeResource(tp.pool))  #218 (line in Coconut source)
    assert unIO(timeout(20000, takeResource(tp.pool))) == nothing  #219 (line in Coconut source)
    done = unIO(newEmptyMVar)  #220 (line in Coconut source)
    unIO(forkIO((_coconut_op_U3e_U3e_U3e_U3d)(withResource(tp.pool, pure), _coconut_partial(putMVar, done))))  #221 (line in Coconut source)
    wait_until(lambda: len(stripes(tp.pool)[0].queue) == 2)  #222 (line in Coconut source)
    unIO(putResource(local, x))  #223 (line in Coconut source)
    assert unIO(timeout(5000000, takeMVar(done))) == Just(x)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_giving_up)  #215 (line in Coconut source)


def test_creating_fails() -> None:  #227 (line in Coconut source)
    entered = unIO(newEmptyMVar)  #228 (line in Coconut source)
    gate = unIO(newEmptyMVar)  #229 (line in Coconut source)
    pool: Pool[int] = unIO(newPool(defaultPoolConfig((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(  #230 (line in Coconut source)
        putMVar(entered, ()), takeMVar(gate)), throwIO(Boom())),  #231 (line in Coconut source)
        lambda _: pure(()),  #232 (line in Coconut source)
        100,  #233 (line in Coconut source)
        1)))  #234 (line in Coconut source)
    first = unIO(newEmptyMVar)  #236 (line in Coconut source)
    second = unIO(newEmptyMVar)  #237 (line in Coconut source)
    unIO(forkIO((_coconut_op_U3e_U3e_U3e_U3d)(try_(withResource(pool, pure)), _coconut_partial(putMVar, first))))  #238 (line in Coconut source)
    unIO(takeMVar(entered))  #239 (line in Coconut source)
    unIO(forkIO((_coconut_op_U3e_U3e_U3e_U3d)(try_(withResource(pool, pure)), _coconut_partial(putMVar, second))))  #240 (line in Coconut source)
    wait_until(lambda: is_queued(pool))  #241 (line in Coconut source)
    # the second is woken up, to try creating one itself
    unIO(putMVar(gate, ()))  #243 (line in Coconut source)
    assert (isinstance)(unIO(takeMVar(first)), Left)  #244 (line in Coconut source)
    unIO((_coconut_op_U3e_U3e_U3e)(takeMVar(entered), putMVar(gate, ())))  #245 (line in Coconut source)
    assert (isinstance)(unIO(takeMVar(second)), Left)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_creating_fails)  #227 (line in Coconut source)


def test_introspection() -> None:  #249 (line in Coconut source)
    tp = unIO(mk_pool(1, adjust=_coconut_partial(setPoolLabel, "label")))  #250 (line in Coconut source)
    new, local = unIO(I.takeResource(tp.pool))  #251 (line in Coconut source)
    assert (new.resource, new.poolLabel, new.stripeNumber, new.availableResources, new.acquisition) == (  #252 (line in Coconut source)
        1, "label", 1, 0, I.Immediate())  #253 (line in Coconut source)
    assert (isinstance)(new.creationTime, Just)  #255 (line in Coconut source)
    done = unIO(newEmptyMVar)  #256 (line in Coconut source)
    unIO(forkIO((_coconut_op_U3e_U3e_U3e_U3d)(I.takeResource(tp.pool), _coconut_partial(putMVar, done))))  #257 (line in Coconut source)
    wait_until(lambda: is_queued(tp.pool))  #258 (line in Coconut source)
    unIO(putResource(local, new.resource))  #259 (line in Coconut source)
    delayed, _ = unIO(takeMVar(done))  #260 (line in Coconut source)
    assert delayed.acquisition == I.Delayed()  #261 (line in Coconut source)
    assert delayed.creationTime == nothing, TYPE_CHECKING or _coconut_assert_msg('delayed.creationTime == nothing', 'delayed.creationTime', delayed.creationTime, 'nothing', nothing)  #262 (line in Coconut source)
    unIO(putResource(local, new.resource))  #263 (line in Coconut source)
    assert unIO(I.withResource(tp.pool, _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.acquisition) if TYPE_CHECKING else _coconut.operator.attrgetter("acquisition")), (pure, 0, False)))) == I.Immediate()  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_introspection)  #249 (line in Coconut source)


@pytest.mark.parametrize("num", [1, 4])  #267 (line in Coconut source)
def test_stress(num: int) -> None:  #268 (line in Coconut source)
    tp = unIO(mk_pool(8, adjust=_coconut_partial(setNumStripes, Just(num))))  #269 (line in Coconut source)

    @_coconut_tco  #271 (line in Coconut source)
    def worker(i: int) -> IO[Unit]:  #271 (line in Coconut source)
        return _coconut_tail_call_of(replicateM_)(20, try_(  #271 (line in Coconut source)
            withResource(  #272 (line in Coconut source)
                tp.pool, lambda _: (_coconut_op_U3e_U3e_U3e)(threadDelay(100), when(i % 5 == 0, throwIO(Boom())))),  #273 (line in Coconut source)
            Boom))  #275 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(worker, None, lambda: {"int": lambda: int, "IO": lambda: IO, "Unit": lambda: Unit})  #271 (line in Coconut source)


    unIO(mapConcurrently_(worker, range(30)))  #278 (line in Coconut source)
    left = stripes(tp.pool)  #279 (line in Coconut source)
    assert sum((stripe.available for stripe in left)) == 8  #280 (line in Coconut source)
    assert sum((len(stripe.cache) for stripe in left)) == unIO(readIORef(tp.createdCount)) - unIO(  #281 (line in Coconut source)
        readIORef(tp.freedCount))  #282 (line in Coconut source)
    assert not is_queued(tp.pool)  #284 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stress)  #267 (line in Coconut source)
