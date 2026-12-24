#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x92f3fbe4

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../prelude-source/tests/test_extra_io.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the extra package's modules about effects, pairs, and Eithers."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
import math  #4 (line in Coconut source)

from prelude import Just  #6 (line in Coconut source)
from prelude import nothing  #6 (line in Coconut source)
from prelude import Left  #6 (line in Coconut source)
from prelude import Right  #6 (line in Coconut source)
from prelude import IO  #6 (line in Coconut source)
from prelude import unIO  #6 (line in Coconut source)
from prelude import bind  #6 (line in Coconut source)
from prelude import seqM  #6 (line in Coconut source)
from prelude import pure  #6 (line in Coconut source)
from prelude.tests.helpers import raised  #7 (line in Coconut source)
import prelude.Control.Concurrent.Extra as C  #8 (line in Coconut source)
import prelude.Control.Exception.Extra as E  #9 (line in Coconut source)
import prelude.Data.Either.Extra as Ei  #10 (line in Coconut source)
import prelude.Data.Tuple.Extra as Tu  #11 (line in Coconut source)
from prelude.Numeric.Extra import showDP  #12 (line in Coconut source)
from prelude.Numeric.Extra import intToDouble  #12 (line in Coconut source)
import prelude.System.Directory.Extra as D  #13 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #14 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #14 (line in Coconut source)
from prelude.System.FilePath import _coconut_op_U3c_U2f_U3e  #15 (line in Coconut source)
from prelude.System.FilePath import takeFileName  #15 (line in Coconut source)
import prelude.System.IO.Extra as I  #16 (line in Coconut source)
import prelude.System.Process.Extra as P  #17 (line in Coconut source)
import prelude.System.Time.Extra as Ti  #18 (line in Coconut source)


@_coconut_tco  #21 (line in Coconut source)
def _failing(times: int, log: T.List[int]) -> IO[int]:  #21 (line in Coconut source)
    """An action that fails the first few times that it's run."""  #22 (line in Coconut source)

    def go() -> int:  #24 (line in Coconut source)
        log.append(1)  # NOQA (counting the runs)  #25 (line in Coconut source)
        if len(log) <= times:  #26 (line in Coconut source)
            raise ValueError(str(len(log)))  #27 (line in Coconut source)
        return len(log)  #28 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"int": lambda: int})  #24 (line in Coconut source)


    return _coconut_tail_call_of(IO)(go)  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failing)  #21 (line in Coconut source)


def test_either() -> None:  #33 (line in Coconut source)
    assert (Ei.fromEither(Left(1)), Ei.fromEither(Right(2))) == (1, 2)  #34 (line in Coconut source)
    assert (Ei.eitherToMaybe(Left(1)), Ei.eitherToMaybe(Right(2))) == (nothing, Just(2))  #35 (line in Coconut source)
    assert (Ei.maybeToEither("e", nothing), Ei.maybeToEither("e", Just(1))) == (  #36 (line in Coconut source)
        Left("e"), Right(1))  #37 (line in Coconut source)
    assert (Ei.mapLeft((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Left(1)), Ei.mapRight((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Left(1)), Ei.mapRight((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Right(1))) == (  #39 (line in Coconut source)
        Left(2), Left(1), Right(2))  #40 (line in Coconut source)
    assert list(Ei.lefts([Left(1), Right(2)])) == [1,]  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_either)  #33 (line in Coconut source)


def test_tuple() -> None:  #45 (line in Coconut source)
    assert (Tu.dupe(12), Tu.both((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (1, 2)), Tu.swap((1, 2))) == (  #46 (line in Coconut source)
        (12, 12), (2, 3), (2, 1))  #47 (line in Coconut source)
    assert Tu.firstM(lambda x: [x - 1, x + 1], (1, "test")) == [(0, "test"), (2, "test")]  #49 (line in Coconut source)
    assert Tu.secondM(lambda x: [str.lower(x), str.upper(x)], (1, "tEst")) == [  #50 (line in Coconut source)
        (1, "test"), (1, "TEST")]  #51 (line in Coconut source)
    t = (1, 2, 3)  #53 (line in Coconut source)
    assert (Tu.fst3(t), Tu.snd3(t), Tu.thd3(t)) == t  #54 (line in Coconut source)
    assert (Tu.first3(str, t), Tu.second3(str, t), Tu.third3(str, t)) == (  #55 (line in Coconut source)
        ("1", 2, 3), (1, "2", 3), (1, 2, "3"))  #56 (line in Coconut source)
    def _coconut_lambda_0(t: T.Any):  #60 (line in Coconut source)
        return sum(t)  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #58 (line in Coconut source)
            lambda: {"T": lambda: T})  #60 (line in Coconut source)



    def _coconut_lambda_1(x: int, y: int, z: int):  #61 (line in Coconut source)
        return x * y + z  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #58 (line in Coconut source)
            lambda: {"int": lambda: int})  #61 (line in Coconut source)



    assert ((  #58 (line in Coconut source)
            Tu.curry3(_coconut_lambda_0)(1, 2, 3),  #60 (line in Coconut source)
            Tu.uncurry3(_coconut_lambda_1)(t))  #61 (line in Coconut source)
        == (6, 5))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tuple)  #45 (line in Coconut source)


def test_numeric() -> None:  #67 (line in Coconut source)
    assert (showDP(4, math.pi), showDP(0, math.pi), showDP(2, 3), intToDouble(1)) == (  #68 (line in Coconut source)
        "3.1416", "3", "3.00", 1.0)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_numeric)  #67 (line in Coconut source)


def test_exceptions() -> None:  #73 (line in Coconut source)
    log1: T.List[int] = []  #74 (line in Coconut source)
    log2: T.List[int] = []  #75 (line in Coconut source)
    log3: T.List[int] = []  #76 (line in Coconut source)
    assert unIO(E.retry(3, _failing(2, log1))) == 3  #77 (line in Coconut source)
    assert str(raised(lambda: unIO(E.retry(2, _failing(5, log2))))) == "2"  #78 (line in Coconut source)
    assert (  #79 (line in Coconut source)
        str(raised(lambda: unIO(E.retryBool(const(False), 5, _failing(5, log3))))) == "1")  #80 (line in Coconut source)
    assert (len(log1), len(log2), len(log3)) == (3, 2, 1)  #82 (line in Coconut source)
    assert raised(lambda: unIO(E.retry(0, pure(1)))) is not None  #83 (line in Coconut source)
    assert unIO(E.ignore(_failing(1, []))) == ()  #84 (line in Coconut source)
    is_value = lambda exc: isinstance(exc, ValueError)  #85 (line in Coconut source)
    assert unIO(E.catchBool(is_value, _failing(1, []), lambda _: pure("caught"))) == "caught"  #86 (line in Coconut source)
    assert unIO(E.handleBool(is_value, lambda _: pure("caught"), _failing(1, []))) == "caught"  #87 (line in Coconut source)
    assert (  #88 (line in Coconut source)
        (isinstance)(  #92 (line in Coconut source)
        raised(  #89 (line in Coconut source)
            lambda: unIO(E.catchBool(const(False), _failing(1, []), lambda _: pure("caught")))),  #90 (line in Coconut source)
        ValueError))  #92 (line in Coconut source)
    assert (unIO(E.tryBool(is_value, pure(1))), (isinstance)(unIO(E.tryBool(is_value, _failing(1, []))), Left)) == (  #94 (line in Coconut source)
        Right(1), True)  #95 (line in Coconut source)
    assert unIO(E.assertIO(True)) == ()  #97 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(E.assertIO(False))), E.AssertionFailed)  #98 (line in Coconut source)
    assert "Hello" in str(raised(lambda: unIO(E.errorIO("Hello"))))  #99 (line in Coconut source)
    assert "boom" in unIO(E.showException(ValueError("boom")))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions)  #73 (line in Coconut source)


def test_once() -> None:  #103 (line in Coconut source)
    log: T.List[int] = []  #104 (line in Coconut source)
    run = unIO(C.once(_failing(0, log)))  #105 (line in Coconut source)
    assert log == []  #106 (line in Coconut source)
    assert (unIO(run), unIO(run), log) == (1, 1, [1,])  #107 (line in Coconut source)
    failing: T.List[int] = []  #108 (line in Coconut source)
    bad = unIO(C.once(_failing(1, failing)))  #109 (line in Coconut source)
    assert [str(raised(lambda: unIO(bad))) for _ in range(2)] == ["1", "1"]  #110 (line in Coconut source)
    assert failing == [1,]  #111 (line in Coconut source)
    forked: T.List[int] = []  #112 (line in Coconut source)
    result = unIO(C.onceFork(_failing(0, forked)))  #113 (line in Coconut source)
    assert (unIO(result), unIO(result), forked) == (1, 1, [1,])  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_once)  #103 (line in Coconut source)


def test_locks_and_barriers() -> None:  #117 (line in Coconut source)
    lock = unIO(C.newLock)  #118 (line in Coconut source)
    assert unIO(C.withLock(lock, C.withLockTry(lock, pure(1)))) == nothing  #119 (line in Coconut source)
    assert (unIO(C.withLockTry(lock, pure(1))), unIO(C.withLock(lock, pure(2)))) == (  #120 (line in Coconut source)
        Just(1), 2)  #121 (line in Coconut source)
    assert (  #123 (line in Coconut source)
        (isinstance)(raised(lambda: unIO(C.withLockTry(lock, _failing(1, [])))), ValueError))  #124 (line in Coconut source)
    assert unIO(C.withLockTry(lock, pure(1))) == Just(1)  #126 (line in Coconut source)
    var = unIO(C.newVar(1))  #127 (line in Coconut source)
    unIO(C.modifyVar_(var, lambda x: pure(x + 1)))  #128 (line in Coconut source)
    assert (unIO(C.modifyVar(var, lambda x: pure((x * 5, x)))), unIO(C.readVar(var))) == (  #129 (line in Coconut source)
        2, 10)  #130 (line in Coconut source)
    unIO(C.writeVar(var, 7))  #132 (line in Coconut source)
    assert (unIO(C.withVar(var, pure)), unIO(C.withNumCapabilities(4, pure(1)))) == (  #133 (line in Coconut source)
        7, 1)  #134 (line in Coconut source)
    barrier = unIO(C.newBarrier)  #136 (line in Coconut source)
    assert unIO(C.waitBarrierMaybe(barrier)) == nothing  #137 (line in Coconut source)
    unIO(C.forkIO(C.signalBarrier(barrier, 5)))  #138 (line in Coconut source)
    assert (unIO(C.waitBarrier(barrier)), unIO(C.waitBarrierMaybe(barrier))) == (  #139 (line in Coconut source)
        5, Just(5))  #140 (line in Coconut source)
    assert "already" in str(raised(lambda: unIO(C.signalBarrier(barrier, 6))))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_locks_and_barriers)  #117 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _touch(root: str, names: T.List[str]) -> None:  #145 (line in Coconut source)
    def _coconut_where_dirname_0(path):  #146 (line in Coconut source)
        return path.rpartition("/")[0]  #158 (line in Coconut source)



    return _coconut_tail_call_of((const(None)))(  #146 (line in Coconut source)
        consume(  #147 (line in Coconut source)
            map(  #148 (line in Coconut source)
                lambda name: unIO(  #149 (line in Coconut source)
                    (seqM)(  #151 (line in Coconut source)
                    D.createDirectoryIfMissing(True, _coconut_where_dirname_0((_coconut_op_U3c_U2f_U3e)(root, name))),  #150 (line in Coconut source)
                    I.writeFile((_coconut_op_U3c_U2f_U3e)(root, name), ""))),  #151 (line in Coconut source)
                names)))  #153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_touch)  #145 (line in Coconut source)


def test_files() -> None:  #161 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def listing(op: _coconut.typing.Callable[[str], IO[T.List[str]]], names: T.List[str]) -> T.List[str]:  #162 (line in Coconut source)
        @_coconut_tco  #163 (line in Coconut source)
        def go(root: str) -> IO[T.List[str]]:  #163 (line in Coconut source)
            _touch(root, names)  #164 (line in Coconut source)
            return _coconut_tail_call_of((bind))(op(root),  #165 (line in Coconut source)
                (lambda paths: pure([path[len(root) + 1:] for path in paths])))  #166 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"str": lambda: str, "IO": lambda: IO, "T": lambda: T})  #163 (line in Coconut source)


        return _coconut_tail_call_of(unIO)(I.withTempDir(go))  #169 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(listing, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "IO": lambda: IO, "T": lambda: T})  #162 (line in Coconut source)


    names = ["bar.txt", "foo/baz.txt", ".foo/baz2.txt", "zoo"]  #171 (line in Coconut source)
    assert listing(D.listContents, names[:2] + ["zoo",]) == ["bar.txt", "foo", "zoo"]  #172 (line in Coconut source)
    assert listing(D.listDirectories, names) == [".foo", "foo"]  #173 (line in Coconut source)
    assert listing(D.listFiles, names) == ["bar.txt", "zoo"]  #174 (line in Coconut source)
    assert sorted(listing(D.listFilesRecursive, names)) == sorted(names)  #175 (line in Coconut source)
    visible = lambda path: pure(not takeFileName(path).startswith("."))  #176 (line in Coconut source)
    assert listing(_coconut_partial(D.listFilesInside, visible), names) == [  #177 (line in Coconut source)
        "bar.txt", "zoo", "foo/baz.txt"]  #178 (line in Coconut source)
    assert listing(_coconut_lambda_partial(D.listFilesInside, lambda _: pure(False)), names) == []  #180 (line in Coconut source)
    assert unIO(  #181 (line in Coconut source)
        I.withTempDir(  #182 (line in Coconut source)
            lambda root: (seqM)(D.createDirectoryPrivate((_coconut_op_U3c_U2f_U3e)(root, "x")), D.doesDirectoryExist((_coconut_op_U3c_U2f_U3e)(  #183 (line in Coconut source)
                root, "x")))))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #161 (line in Coconut source)


def test_temporary_files() -> None:  #190 (line in Coconut source)
    assert ((  #191 (line in Coconut source)
            unIO(I.withTempFile(D.doesFileExist)),  #193 (line in Coconut source)
            unIO(I.withTempDir(D.doesDirectoryExist)))  #194 (line in Coconut source)
        == (True, True))  #196 (line in Coconut source)
    assert ((  #198 (line in Coconut source)
            unIO((bind)(I.withTempFile(pure), D.doesFileExist)),  #200 (line in Coconut source)
            unIO((bind)(I.withTempDir(pure), D.doesDirectoryExist)))  #201 (line in Coconut source)
        == (False, False))  #203 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    def same(x: str, y: str) -> bool:  #205 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(I.withTempFile(lambda f1: I.withTempFile(lambda f2:  #205 (line in Coconut source)
            ((seqM)((seqM)(I.writeFileUTF8(f1, x), I.writeFileUTF8(f2, y)), I.fileEq(f1, f2))))))  #206 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same, None, lambda: {"str": lambda: str, "bool": lambda: bool})  #205 (line in Coconut source)


    assert (same("a", "a"), same("a", "b")) == (True, False)  #208 (line in Coconut source)
    assert (  #209 (line in Coconut source)
        unIO(I.withTempFile(lambda f: (seqM)(I.writeFileUTF8(f, "é\r\n"), I.readFileUTF8(f))))  #210 (line in Coconut source)
        == "é\r\n")  #211 (line in Coconut source)
    assert (  #213 (line in Coconut source)
        unIO(I.withTempFile(lambda f: (seqM)(I.writeFileUTF8(f, "é"), I.readFileBinary(f))))  #214 (line in Coconut source)
        == "\xc3\xa9")  #215 (line in Coconut source)
    assert (  #217 (line in Coconut source)
        unIO(  #218 (line in Coconut source)
            I.withTempFile(  #219 (line in Coconut source)
                lambda f: (seqM)(I.writeFileBinary(f, "\xff\n"), I.readFileBinary(f))))  #220 (line in Coconut source)
        == "\xff\n")  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_temporary_files)  #190 (line in Coconut source)


def test_output() -> None:  #227 (line in Coconut source)
    assert unIO(I.captureOutput(I.putStrLn("1"))) == ("1\n", ())  #228 (line in Coconut source)
    assert unIO(P.systemOutput("echo out; echo err >&2; exit 3")) == (  #229 (line in Coconut source)
        ExitFailure(3), "out\nerr\n")  #230 (line in Coconut source)
    assert (unIO(P.systemOutput("echo out")), unIO(P.systemOutput_("echo out"))) == (  #232 (line in Coconut source)
        (ExitSuccess(), "out\n"), "out\n")  #233 (line in Coconut source)
    assert unIO(P.system_("true")) == ()  #235 (line in Coconut source)
    assert "exit 3" in str(raised(lambda: unIO(P.system_("exit 3"))))  #236 (line in Coconut source)
    assert raised(lambda: unIO(P.systemOutput_("exit 3"))) is not None  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_output)  #227 (line in Coconut source)


def test_time() -> None:  #240 (line in Coconut source)
    assert [Ti.showDuration(x) for x in (3.435, 623.8, 62003.8, 1e8)] == [  #241 (line in Coconut source)
        "3.44s", "10m24s", "17h13m", "27777h47m"]  #242 (line in Coconut source)
    taken, x = unIO(Ti.duration((seqM)(Ti.sleep(0.02), pure(5))))  #244 (line in Coconut source)
    assert (0.015 < taken < 5, x) == (True, 5)  #245 (line in Coconut source)
    assert (unIO(Ti.timeout(-3, pure(1))), unIO(Ti.timeout(5, pure(1))), unIO(Ti.timeout(0.02, Ti.sleep(5)))) == (  #246 (line in Coconut source)
        nothing, Just(1), nothing)  #247 (line in Coconut source)
    elapsed = unIO(Ti.offsetTime)  #249 (line in Coconut source)
    times = [unIO(elapsed) for _ in range(5)]  #250 (line in Coconut source)
    assert times == sorted(times)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_time)  #240 (line in Coconut source)


def test_encodings_and_strings() -> None:  #254 (line in Coconut source)
    assert (  #255 (line in Coconut source)
        unIO(  #256 (line in Coconut source)
            I.withTempFile(  #257 (line in Coconut source)
                lambda f: (seqM)(I.writeFileEncoding(I.latin1, f, "é"), I.readFileEncoding(  #258 (line in Coconut source)
                    I.latin1, f))))  #259 (line in Coconut source)
        == "é")  #263 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #265 (line in Coconut source)
        if TYPE_CHECKING:  #265 (line in Coconut source)
            d = _coconut.typing.cast(_coconut.typing.Any, None)  #265 (line in Coconut source)
        else:  #265 (line in Coconut source)
            try: d = _coconut_lambda_locals_0['d'] if 'd' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #265 (line in Coconut source)
            except _coconut.NameError: pass  #265 (line in Coconut source)
        @_coconut_tco  #265 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #265 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #265 (line in Coconut source)
            if TYPE_CHECKING:  #265 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #265 (line in Coconut source)
                _coconut_match_set_name_remove = _coconut_sentinel  #265 (line in Coconut source)
                path = _coconut_sentinel  #265 (line in Coconut source)
                remove = _coconut_sentinel  #265 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #268 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #265 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #265 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((path, remove))', _coconut_match_args, _coconut_match_kwargs)  #265 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #265 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #265 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((path, remove))', _coconut_match_args, _coconut_match_kwargs)  #265 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_match_temp_0[0]  #265 (line in Coconut source)
            _coconut_match_set_name_remove = _coconut_match_temp_0[1]  #265 (line in Coconut source)
            if _coconut_match_kwargs:  #265 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((path, remove))', _coconut_match_args, _coconut_match_kwargs)  #265 (line in Coconut source)
            path = _coconut_match_set_name_path  #265 (line in Coconut source)
            remove = _coconut_match_set_name_remove  #265 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #265 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((path, remove))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #265 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(remove, pure(path.startswith(d)))  #268 (line in Coconut source)

        return _coconut_lambda_2  #265 (line in Coconut source)
    assert unIO(  #265 (line in Coconut source)
        I.withTempDir(  #266 (line in Coconut source)
            lambda d: (bind)(I.newTempFileWithin(d), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: d, )))))))  #267 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #272 (line in Coconut source)
        if TYPE_CHECKING:  #272 (line in Coconut source)
            d = _coconut.typing.cast(_coconut.typing.Any, None)  #275 (line in Coconut source)
        else:  #272 (line in Coconut source)
            try: d = _coconut_lambda_locals_1['d'] if 'd' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #272 (line in Coconut source)
            except _coconut.NameError: pass  #272 (line in Coconut source)
        @_coconut_tco  #272 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #272 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #272 (line in Coconut source)
                _coconut_match_set_name_remove = _coconut_sentinel  #272 (line in Coconut source)
                path = _coconut_sentinel  #272 (line in Coconut source)
                remove = _coconut_sentinel  #272 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #276 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #272 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #272 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((path, remove))', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #272 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #272 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((path, remove))', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_match_temp_1[0]  #272 (line in Coconut source)
            _coconut_match_set_name_remove = _coconut_match_temp_1[1]  #272 (line in Coconut source)
            if _coconut_match_kwargs:  #272 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((path, remove))', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)
            path = _coconut_match_set_name_path  #272 (line in Coconut source)
            remove = _coconut_match_set_name_remove  #272 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #272 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((path, remove))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #272 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(remove, D.doesPathExist(path))  #276 (line in Coconut source)

        return _coconut_lambda_3  #272 (line in Coconut source)
    assert (  #272 (line in Coconut source)
        unIO(  #273 (line in Coconut source)
            I.withTempDir(  #274 (line in Coconut source)
                lambda d: (bind)(I.newTempDirWithin(d), (_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: d, )))))))  #275 (line in Coconut source)
        == False)  #280 (line in Coconut source)

    def broken() -> T.Iterator[str]:  #283 (line in Coconut source)
        yield "test"  #284 (line in Coconut source)
        raise ValueError("undefined")  #285 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(broken, None, lambda: {"T": lambda: T, "str": lambda: str})  #283 (line in Coconut source)


    assert (unIO(E.stringException("test")), unIO(E.stringException(broken()))) == (  #287 (line in Coconut source)
        "test", "test<Exception>")  #288 (line in Coconut source)
    assert (  #290 (line in Coconut source)
        raised(lambda: Ei.fromLeft_(Right(1))) is not None and Ei.fromRight_(Right(1)) == 1)  #291 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_encodings_and_strings)  #254 (line in Coconut source)
