#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdde37b57

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_do.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for do notation with async functions (and among and Monadic)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

from prelude.base.types import Maybe  #5 (line in Coconut source)
from prelude.base.types import Just  #5 (line in Coconut source)
from prelude.base.types import nothing  #5 (line in Coconut source)
from prelude.base.types import Either  #5 (line in Coconut source)
from prelude.base.types import Left  #5 (line in Coconut source)
from prelude.base.types import Right  #5 (line in Coconut source)
from prelude.base.types import Unit  #5 (line in Coconut source)
from prelude.base.classes import Monadic  #6 (line in Coconut source)
from prelude.base.classes import pure  #6 (line in Coconut source)
from prelude.base.classes import guard  #6 (line in Coconut source)
from prelude.base.classes import bind  #6 (line in Coconut source)
from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.do_notation import among  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.io import runIO  #8 (line in Coconut source)
from prelude.base.io import readFile  #8 (line in Coconut source)
from prelude.base.io import writeFile  #8 (line in Coconut source)
from prelude.base.foldable import mapM_  #9 (line in Coconut source)
from prelude.Data.IORef import newIORef  #10 (line in Coconut source)
from prelude.Data.IORef import readIORef  #10 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #10 (line in Coconut source)
from prelude.Control.Monad.State import State  #11 (line in Coconut source)
from prelude.Control.Monad.State import get  #11 (line in Coconut source)
from prelude.Control.Monad.State import put  #11 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #11 (line in Coconut source)
from prelude.Control.Monad.State import runState  #11 (line in Coconut source)
from prelude.Control.Monad.Reader import Reader  #12 (line in Coconut source)
from prelude.Control.Monad.Reader import asks  #12 (line in Coconut source)
from prelude.Control.Monad.Reader import runReader  #12 (line in Coconut source)
from prelude.Control.Monad.Writer import Writer  #13 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #13 (line in Coconut source)
from prelude.Control.Monad.Writer import runWriter  #13 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #14 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #14 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #14 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #14 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #14 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #14 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #14 (line in Coconut source)
from prelude.Control.Monad.STM import check  #14 (line in Coconut source)
from prelude.Control.Monad.Logic import Logic  #15 (line in Coconut source)
from prelude.Control.Monad.Logic import choose  #15 (line in Coconut source)
from prelude.Control.Monad.Logic import observeAll  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  #16 (line in Coconut source)
from prelude.Control.Monad.State.Class import get as getM  #17 (line in Coconut source)
from prelude.Control.Monad.State.Class import put as putM  #17 (line in Coconut source)
from prelude.base.classes import lift  #18 (line in Coconut source)
from prelude.tests.helpers import raised  #19 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #20 (line in Coconut source)
from prelude.Text.Parsec import char  #20 (line in Coconut source)
from prelude.Text.Parsec import digit  #20 (line in Coconut source)
from prelude.Text.Parsec import many1  #20 (line in Coconut source)
from prelude.Text.Parsec import sepBy  #20 (line in Coconut source)
from prelude.Text.Parsec import parse  #20 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #21 (line in Coconut source)
from prelude.Test.QuickCheck import choose as chooseGen  #21 (line in Coconut source)
from prelude.Test.QuickCheck import vectorOf  #21 (line in Coconut source)
from prelude.Test.QuickCheck import generate  #21 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #22 (line in Coconut source)


@_coconut_tco  #25 (line in Coconut source)
def half(n: int) -> Maybe[int]:  #25 (line in Coconut source)
    if n % 2 == 0:  #25 (line in Coconut source)
        return _coconut_tail_call_of(Just)(n // 2)  #25 (line in Coconut source)
    return nothing  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(half)  #25 (line in Coconut source)


@do  #28 (line in Coconut source)
async def halves(x: int, y: int=4) -> Maybe[int]:  #29 (line in Coconut source)
    """Half of each, added."""  #30 (line in Coconut source)
    a = await half(x)  #31 (line in Coconut source)
    b = await half(y)  #32 (line in Coconut source)
    return Just(a + b)  #33 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(halves)  #28 (line in Coconut source)


def test_do_maybe() -> None:  #36 (line in Coconut source)
    assert halves(2) == Just(3)  #37 (line in Coconut source)
    assert halves(2, y=8) == Just(5)  #38 (line in Coconut source)
    assert halves(1) == nothing  #39 (line in Coconut source)
    assert halves(2, 3) == nothing  #40 (line in Coconut source)
    assert halves.__name__ == "halves", _coconut_assert_msg('halves.__name__ == "halves"', 'halves.__name__', halves.__name__)  #41 (line in Coconut source)
    assert halves.__doc__ == "Half of each, added.", _coconut_assert_msg('halves.__doc__ == "Half of each, added."', 'halves.__doc__', halves.__doc__)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do_maybe)  #36 (line in Coconut source)


@do  #45 (line in Coconut source)
async def quarter(n: int) -> Maybe[int]:  #46 (line in Coconut source)
    return half(await half(n))  #46 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(quarter)  #45 (line in Coconut source)


@do  #49 (line in Coconut source)
async def all_halves(ns: _coconut.typing.Sequence[int]) -> Maybe[T.List[int]]:  #50 (line in Coconut source)
    return Just([await half(n) for n in ns])  #50 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(all_halves)  #49 (line in Coconut source)


@do  #53 (line in Coconut source)
async def piped(n: int) -> Maybe[int]:  #54 (line in Coconut source)
    return Just((await half(n)) + 1)  #54 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(piped)  #53 (line in Coconut source)


def test_do_expressions() -> None:  #57 (line in Coconut source)
    assert [quarter(n) for n in (8, 6, 5)] == [Just(2), nothing, nothing]  #58 (line in Coconut source)
    assert all_halves([2, 4]) == Just([1, 2])  #59 (line in Coconut source)
    assert all_halves([2, 3]) == nothing  #60 (line in Coconut source)
    assert piped(4) == Just(3)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do_expressions)  #57 (line in Coconut source)


@do  #64 (line in Coconut source)
async def checked_div(x: int, y: int) -> Either[str, int]:  #65 (line in Coconut source)
    if y == 0:  #66 (line in Coconut source)
        await Left("division by zero")  #67 (line in Coconut source)
    return Right(x // y)  #68 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(checked_div)  #64 (line in Coconut source)


def test_do_either() -> None:  #71 (line in Coconut source)
    assert checked_div(6, 2) == Right(3)  #72 (line in Coconut source)
    assert checked_div(6, 0) == Left("division by zero")  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do_either)  #71 (line in Coconut source)


@do  #76 (line in Coconut source)
async def pythagorean(n: int) -> T.List[(_coconut.typing.Tuple[int, int, int])]:  #77 (line in Coconut source)
    a = await among([*range(1, n),])  #78 (line in Coconut source)
    b = await among([*range(a, n),])  #79 (line in Coconut source)
    c = await among([*range(b, n),])  #80 (line in Coconut source)
    await guard(a**2 + b**2 == c**2)  #81 (line in Coconut source)
    return [(a, b, c),]  #82 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(pythagorean)  #76 (line in Coconut source)


@do  #85 (line in Coconut source)
async def logic_pair() -> Logic[(_coconut.typing.Tuple[int, str])]:  #86 (line in Coconut source)
    n = await choose([1, 2])  #87 (line in Coconut source)
    s = await choose("ab")  #88 (line in Coconut source)
    return pure((n, s))  #89 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(logic_pair)  #85 (line in Coconut source)


@do  #92 (line in Coconut source)
async def grid() -> NonEmpty[int]:  #93 (line in Coconut source)
    x = await NonEmpty(1, [2,])  #94 (line in Coconut source)
    y = await NonEmpty(10, [20,])  #95 (line in Coconut source)
    return NonEmpty(x + y, [])  #96 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(grid)  #92 (line in Coconut source)


def test_do_replays() -> None:  #99 (line in Coconut source)
    assert pythagorean(14) == [(3, 4, 5), (5, 12, 13), (6, 8, 10)]  #100 (line in Coconut source)
    assert observeAll(logic_pair()) == [(1, "a"), (1, "b"), (2, "a"), (2, "b")]  #101 (line in Coconut source)
    assert grid() == NonEmpty(11, [21, 12, 22])  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do_replays)  #99 (line in Coconut source)


@do  #105 (line in Coconut source)
async def fresh_name(prefix: str) -> State[int, str]:  #106 (line in Coconut source)
    n = await get  #107 (line in Coconut source)
    await put(n + 1)  #108 (line in Coconut source)
    return State.__pure__(f"{prefix}{n}")  #109 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(fresh_name)  #105 (line in Coconut source)


@do  #112 (line in Coconut source)
async def names() -> State[int, (_coconut.typing.Tuple[str, str])]:  #113 (line in Coconut source)
    return pure((await fresh_name("x"), await fresh_name("y")))  #114 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(names)  #112 (line in Coconut source)


@do  #117 (line in Coconut source)
async def greeting() -> Reader[T.Dict[str, str], str]:  #118 (line in Coconut source)
    name = await asks(_coconut.operator.itemgetter(("name")))  #119 (line in Coconut source)
    return pure("hello " + name)  #120 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(greeting)  #117 (line in Coconut source)


@do  #123 (line in Coconut source)
async def logged(x: int) -> Writer[T.List[str], int]:  #124 (line in Coconut source)
    await tell([f"got {x}",])  #125 (line in Coconut source)
    await tell(["done",])  #126 (line in Coconut source)
    return pure(x + 1)  #127 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(logged)  #123 (line in Coconut source)


def test_do_state_reader_writer() -> None:  #130 (line in Coconut source)
    assert runState(names(), 3) == (("x3", "y4"), 5)  #131 (line in Coconut source)
    assert evalState(names(), 0) == ("x0", "y1")  #132 (line in Coconut source)
    assert runReader(greeting(), {"name": "Ada"}) == "hello Ada"  #133 (line in Coconut source)
    assert runWriter(logged(1)) == (2, ["got 1", "done"])  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do_state_reader_writer)  #130 (line in Coconut source)


@do  #137 (line in Coconut source)
async def counter() -> StateT:  #138 (line in Coconut source)
    n = await getM  #139 (line in Coconut source)
    await putM(n + 1)  #140 (line in Coconut source)
    extra = await lift(Just(10))  #141 (line in Coconut source)
    return pure(n + extra)  #142 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(counter)  #137 (line in Coconut source)


def test_do_transformer() -> None:  #145 (line in Coconut source)
    assert evalStateT(counter(), 5) == Just(15)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do_transformer)  #145 (line in Coconut source)


@runIO  #149 (line in Coconut source)
@do  #150 (line in Coconut source)
async def shout(path: str) -> IO[int]:  #151 (line in Coconut source)
    await writeFile(path, "some text")  #152 (line in Coconut source)
    text = await readFile(path)  #153 (line in Coconut source)
    ref = await newIORef(0)  #154 (line in Coconut source)
    await mapM_(lambda _: modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), text)  #155 (line in Coconut source)
    return readIORef(ref)  #156 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(shout)  #149 (line in Coconut source)


@do  #159 (line in Coconut source)
async def count_down(ref: T.Any, n: int) -> IO[Unit]:  #160 (line in Coconut source)
    while await readIORef(ref) < n:  #161 (line in Coconut source)
        await modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #162 (line in Coconut source)
    return pure(())  #163 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(count_down)  #159 (line in Coconut source)


def test_do_io(tmp_path: T.Any) -> None:  #166 (line in Coconut source)
    assert shout(str(tmp_path / "f")) == 9  #167 (line in Coconut source)
    ref = unIO(newIORef(0))  #168 (line in Coconut source)
    unIO(count_down(ref, 5000))  #169 (line in Coconut source)
    assert unIO(readIORef(ref)) == 5000  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do_io)  #166 (line in Coconut source)


@do  #173 (line in Coconut source)
async def transfer(src: TVar[int], dst: TVar[int], n: int) -> STM[Unit]:  #174 (line in Coconut source)
    balance = await readTVar(src)  #175 (line in Coconut source)
    await check(balance >= n)  #176 (line in Coconut source)
    await writeTVar(src, balance - n)  #177 (line in Coconut source)
    return writeTVar(dst, await readTVar(dst) + n)  #178 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(transfer)  #173 (line in Coconut source)


def test_do_stm() -> None:  #181 (line in Coconut source)
    a, b = unIO(newTVarIO(5)), unIO(newTVarIO(1))  #182 (line in Coconut source)
    unIO(atomically(transfer(a, b, 3)))  #183 (line in Coconut source)
    assert (unIO(readTVarIO(a)), unIO(readTVarIO(b))) == (2, 4)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do_stm)  #181 (line in Coconut source)


@do  #187 (line in Coconut source)
async def pair() -> Parsec[(_coconut.typing.Tuple[int, T.List[str]])]:  #188 (line in Coconut source)
    n = int("".join(await many1(digit)))  #189 (line in Coconut source)
    await char(":")  #190 (line in Coconut source)
    items = await sepBy(digit, char(","))  #191 (line in Coconut source)
    return pure((n, items))  #192 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #187 (line in Coconut source)


@do  #195 (line in Coconut source)
async def sized_list() -> Gen[T.List[int]]:  #196 (line in Coconut source)
    n = await chooseGen((1, 3))  #197 (line in Coconut source)
    return vectorOf(n, chooseGen((0, 9)))  #198 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(sized_list)  #195 (line in Coconut source)


def test_do_parsers_and_generators() -> None:  #201 (line in Coconut source)
    assert parse(pair(), "", "12:3,4") == Right((12, ["3", "4"]))  #202 (line in Coconut source)
    assert (isinstance)(parse(pair(), "", "12"), Left)  #203 (line in Coconut source)
    assert 1 <= len(unIO(generate(sized_list()))) <= 3  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do_parsers_and_generators)  #201 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #207 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #208 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #210 (line in Coconut source)
if TYPE_CHECKING:  #207 (line in Coconut source)
    class _coconut_data_fields_Box(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #207 (line in Coconut source)
        __match_args__ = ('value',)  #207 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0'):  #207 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #207 (line in Coconut source)
        @_coconut.property  #207 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #207 (line in Coconut source)
            raise _coconut.NotImplementedError()  #207 (line in Coconut source)
else:  #207 (line in Coconut source)
    class _coconut_data_fields_Box(_coconut.typing.NamedTuple("Box", [("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #207 (line in Coconut source)
        __slots__ = ()  #207 (line in Coconut source)
class Box(_coconut_data_fields_Box[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #207 (line in Coconut source)
    __slots__ = ()  #207 (line in Coconut source)
    _coconut_is_data = True  #207 (line in Coconut source)
    __match_args__ = ('value',)  #207 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #207 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #207 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #207 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #207 (line in Coconut source)
    def __eq__(self, other):  #207 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #207 (line in Coconut source)
    def __hash__(self):  #207 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #207 (line in Coconut source)
    if not TYPE_CHECKING:  #207 (line in Coconut source)
        value: _coconut_typevar_A_0  #207 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #207 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #207 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #207 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #207 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #207 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #207 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #207 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Box[_coconut_typevar_B_0]:  #208 (line in Coconut source)
        return Box(func(self.value))  #208 (line in Coconut source)


    @_coconut_tco  #210 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Box[_coconut_typevar_B_1]]) -> Box[_coconut_typevar_B_1]:  #210 (line in Coconut source)
        return _coconut_tail_call_of(func)(self.value)  #210 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #210 (line in Coconut source)

@do  #213 (line in Coconut source)
async def add_boxes(x: Box[int], y: Box[int]) -> Box[int]:  #214 (line in Coconut source)
    return Box(await x + await y)  #214 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(add_boxes)  #213 (line in Coconut source)


def test_do_own_monad() -> None:  #217 (line in Coconut source)
    assert add_boxes(Box(1), Box(2)) == Box(3)  #218 (line in Coconut source)
    assert (bind)(Box(1), (lambda x: Box(str(x)))) == Box("1")  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do_own_monad)  #217 (line in Coconut source)


async def _coconut_lambda_0(xs: _coconut.typing.Sequence[Maybe[int]]):  #222 (line in Coconut source)
    return Just(sum([await x for x in xs]))  #222 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0)  #222 (line in Coconut source)



add_all = do(_coconut_lambda_0)  #222 (line in Coconut source)


def test_do_lambda() -> None:  #225 (line in Coconut source)
    assert add_all([Just(1), Just(2)]) == Just(3)  #226 (line in Coconut source)
    assert add_all([Just(1), nothing]) == nothing  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do_lambda)  #225 (line in Coconut source)


def test_do_without_an_action_at_the_end() -> None:  #230 (line in Coconut source)
    @do  #231 (line in Coconut source)
    async def plain() -> T.Any:  #232 (line in Coconut source)
        return await StateT(lambda s: Just((s, s))) + 1  #233 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(plain, None, lambda: {"T": lambda: T})  #231 (line in Coconut source)


    err = raised(lambda: evalStateT(plain(), 1))  #235 (line in Coconut source)
    assert (isinstance)(err, TypeError) and "return pure(value)" in str(err)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do_without_an_action_at_the_end)  #230 (line in Coconut source)


def test_awaiting_values() -> None:  #239 (line in Coconut source)
    message = lambda x: str(raised(lambda: _awaiting(x)))  #240 (line in Coconut source)
    assert "among(xs)" in message([1, 2]) and "missing its arguments" in message(len)  #241 (line in Coconut source)
    assert "prelude.Control.Monad.Trans.Class" in message(type("lift", (), {})()) and "only actions" in message(1)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_awaiting_values)  #239 (line in Coconut source)


@do  #245 (line in Coconut source)
async def _awaiting(x: T.Any) -> Maybe[int]:  #246 (line in Coconut source)
    y = await x  #247 (line in Coconut source)
    return Just(y)  #248 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_awaiting)  #245 (line in Coconut source)


def test_long_block() -> None:  #251 (line in Coconut source)
    @do  #252 (line in Coconut source)
    async def many(n: int) -> Maybe[int]:  #253 (line in Coconut source)
        counted = [0,]  #254 (line in Coconut source)
        while counted[0] < n:  #255 (line in Coconut source)
            counted[0] += await Just(1)  # NOQA (a block with a loop in it)  #256 (line in Coconut source)
        return pure(counted[0])  #257 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(many, None, lambda: {"int": lambda: int, "Maybe": lambda: Maybe})  #252 (line in Coconut source)


    assert many(20000) == Just(20000)  #259 (line in Coconut source)

# placeholders are resolved, and end the block, as they would be with bind
    @do  #262 (line in Coconut source)
    async def checked(n: int) -> Maybe[int]:  #263 (line in Coconut source)
        a = await Just(n)  #264 (line in Coconut source)
        b = await pure(a + 1)  #265 (line in Coconut source)
        await guard(b > 2)  #266 (line in Coconut source)
        c = await (Just(b) if b < 10 else nothing)  #267 (line in Coconut source)
        return pure(c)  #268 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(checked, None, lambda: {"int": lambda: int, "Maybe": lambda: Maybe})  #262 (line in Coconut source)


    assert [checked(n) for n in (1, 2, 9)] == [nothing, Just(3), nothing]  #270 (line in Coconut source)

# a list's block is replayed, with the results in order
    @do  #273 (line in Coconut source)
    async def digits() -> T.List[(_coconut.typing.Tuple[int, int, int])]:  #274 (line in Coconut source)
        a = await among([1, 2])  #275 (line in Coconut source)
        b = await among([3, 4])  #276 (line in Coconut source)
        c = await among([5, 6])  #277 (line in Coconut source)
        return [(a, b, c),]  #278 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(digits, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int})  #273 (line in Coconut source)


    assert digits() == [(a, b, c) for a in (1, 2) for b in (3, 4) for c in (5, 6)]  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_block)  #251 (line in Coconut source)


def test_failing_patterns() -> None:  #283 (line in Coconut source)
    _coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #284 (line in Coconut source)

    @do  #284 (line in Coconut source)
    async def first(m: T.Any, like: (_coconut.typing.Callable[[T.Any], _coconut_typevar_M_0])=pure) -> _coconut_typevar_M_0:  #285 (line in Coconut source)
        _coconut_match_to_0 = await m  #286 (line in Coconut source)
        _coconut_match_check_0 = False  #286 (line in Coconut source)
        if TYPE_CHECKING:  #286 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #286 (line in Coconut source)
            x = _coconut_sentinel  #286 (line in Coconut source)
        if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Iterable)):  #286 (line in Coconut source)
            _coconut_match_temp_0 = _coconut.iter(_coconut_match_to_0)  #286 (line in Coconut source)
            _coconut_match_temp_1 = _coconut.tuple(_coconut_iter_getitem(_coconut_match_temp_0, _coconut.slice(None, 1)))  #286 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_1) == 1:  #286 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #286 (line in Coconut source)
                _coconut_match_check_0 = True  #286 (line in Coconut source)
        if _coconut_match_check_0:  #286 (line in Coconut source)
            x = _coconut_match_set_name_x  #286 (line in Coconut source)
        if _coconut_match_check_0 is False:  #286 (line in Coconut source)
            raise _coconut_MatchError('[x] :: _ = await m', _coconut_match_to_0)  #286 (line in Coconut source)

        return like(x)  #287 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(first, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "_coconut_typevar_M_0": lambda: _coconut_typevar_M_0})  #284 (line in Coconut source)


    assert first(Just([1, 2]), Just) == Just(1) and first(Just([]), Just) == nothing  #289 (line in Coconut source)
    assert first(Right([1,]), Right) == Right(1)  #290 (line in Coconut source)
    assert "[x] :: _ = await m" in first(Right([]), Right).x  #291 (line in Coconut source)
    assert (isinstance)((raised(lambda: unIO(first(IO.__pure__([]))))), OSError)  #292 (line in Coconut source)
    assert unIO(evalStateT(first(StateT.__pure__([3,])), 0)) == 3  #293 (line in Coconut source)
    assert evalStateT(first(lift(Just([]))), 0) == nothing  #294 (line in Coconut source)
# (State can't fail)
    assert (isinstance)(raised(lambda: evalState(first(get), [])), MatchError)  #296 (line in Coconut source)

    @do  #298 (line in Coconut source)
    async def ones() -> T.List[str]:  #299 (line in Coconut source)
        _coconut_match_to_1 = await among([(1, "a"), (2, "b"), (1, "c")])  #300 (line in Coconut source)
        _coconut_match_check_1 = False  #300 (line in Coconut source)
        if TYPE_CHECKING:  #300 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #300 (line in Coconut source)
            x = _coconut_sentinel  #300 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_1) == 2) and (_coconut_match_to_1[0] == 1):  #300 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_to_1[1]  #300 (line in Coconut source)
            _coconut_match_check_1 = True  #300 (line in Coconut source)
        if _coconut_match_check_1:  #300 (line in Coconut source)
            x = _coconut_match_set_name_x  #300 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_match_to_1, _coconut.str_like_types)):  #300 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(1, x) = await among([(1, "a"), (2, "b"), (1, "c")])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #300 (line in Coconut source)
        if _coconut_match_check_1 is False:  #300 (line in Coconut source)
            raise _coconut_MatchError('(1, x) = await among([(1, "a"), (2, "b"), (1, "c")])', _coconut_match_to_1)  #300 (line in Coconut source)

        return [x,]  #301 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ones, None, lambda: {"T": lambda: T, "str": lambda: str})  #298 (line in Coconut source)


    assert ones() == ["a", "c"]  #303 (line in Coconut source)

    @do  #305 (line in Coconut source)
    def yielded() -> T.Any:  #306 (line in Coconut source)
        _coconut_match_to_2 = yield [Just(1), nothing, Just(3)]  #307 (line in Coconut source)
        _coconut_match_check_2 = False  #307 (line in Coconut source)
        if TYPE_CHECKING:  #307 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #307 (line in Coconut source)
            x = _coconut_sentinel  #307 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_2, Just):  #307 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #307 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #307 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2[0]  #307 (line in Coconut source)
                _coconut_match_check_2 = True  #307 (line in Coconut source)
        if _coconut_match_check_2:  #307 (line in Coconut source)
            x = _coconut_match_set_name_x  #307 (line in Coconut source)
        if _coconut_match_check_2 is False:  #307 (line in Coconut source)
            raise _coconut_MatchError('Just(x) = yield [Just(1), nothing, Just(3)]', _coconut_match_to_2)  #307 (line in Coconut source)

        return x  #308 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(yielded, None, lambda: {"T": lambda: T})  #305 (line in Coconut source)


    assert yielded() == [1, 3]  #310 (line in Coconut source)

# (only what's awaited, and not other patterns, or those of other functions)
    def inner(x: T.Any) -> T.Any:  #313 (line in Coconut source)
        [y] = x  #314 (line in Coconut source)
        return y  #315 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inner, None, lambda: {"T": lambda: T})  #313 (line in Coconut source)


    @do  #317 (line in Coconut source)
    async def others(m: T.Any) -> T.Any:  #318 (line in Coconut source)
        x = await m  #319 (line in Coconut source)
        _coconut_match_to_3 = x  #320 (line in Coconut source)
        _coconut_match_check_3 = False  #320 (line in Coconut source)
        if _coconut_match_to_3 == "a":  #320 (line in Coconut source)
            _coconut_match_check_3 = True  #320 (line in Coconut source)
        if _coconut_match_check_3 is False:  #320 (line in Coconut source)
            raise _coconut_MatchError('"a" = x', _coconut_match_to_3)  #320 (line in Coconut source)
        elif TYPE_CHECKING:  #320 (line in Coconut source)
            try: assert x is not None  #320 (line in Coconut source)
            finally: pass  #320 (line in Coconut source)

        return Just(inner(x))  #321 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(others, None, lambda: {"T": lambda: T})  #317 (line in Coconut source)


    assert (isinstance)(raised(lambda: others(Just("b"))), MatchError)  #323 (line in Coconut source)
    assert (isinstance)(raised(lambda: others(Just("aa"))), MatchError)  #324 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failing_patterns)  #283 (line in Coconut source)
