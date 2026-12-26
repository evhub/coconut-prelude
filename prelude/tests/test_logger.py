#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4c02cf93

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_logger.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Monad.Logger."""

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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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



import re  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

from prelude import IO  #6 (line in Coconut source)
from prelude import do  #6 (line in Coconut source)
from prelude import pure  #6 (line in Coconut source)
from prelude import seqM  #6 (line in Coconut source)
from prelude import unIO  #6 (line in Coconut source)
from prelude import bind  #6 (line in Coconut source)
from prelude import fmap  #6 (line in Coconut source)
from prelude.base.classes import lift  #7 (line in Coconut source)
from prelude.base.classes import liftIO  #7 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #8 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  #9 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #10 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #10 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #10 (line in Coconut source)
from prelude.Control.Exception import throwIO  #11 (line in Coconut source)
from prelude.Control.Monad import mapM_  #12 (line in Coconut source)
from prelude.Control.Monad.Catch import bracket_  #13 (line in Coconut source)
from prelude.Control.Monad.Catch import catch  #13 (line in Coconut source)
from prelude.Control.Monad.Except import runExceptT  #14 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #14 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelDebug  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelError  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelInfo  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelOther  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelWarn  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import askLoggerIO  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import defaultLoc  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import execWriterLoggingT  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import filterLogger  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import logDebugN  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import logDebugSH  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import logError  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import logErrorNS  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import logInfo  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import logInfoN  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import logInfoCS  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import logOther  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import logOtherN  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import logOtherS  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import logWarnS  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import runChanLoggingT  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import runFileLoggingT  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import runLoggingT  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import runNoLoggingT  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import runStderrLoggingT  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import runStdoutLoggingT  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import runWriterLoggingT  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import toLogStr  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import unChanLoggingT  #15 (line in Coconut source)
from prelude.Control.Monad.Logger import withChannelLogger  #15 (line in Coconut source)
from prelude.Control.Monad.Reader import ask  #47 (line in Coconut source)
from prelude.Control.Monad.Reader import runReaderT  #47 (line in Coconut source)
from prelude.Control.Monad.State import StateT  #48 (line in Coconut source)
from prelude.Control.Monad.State import get  #48 (line in Coconut source)
from prelude.Control.Monad.State import modify  #48 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #48 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef_  #49 (line in Coconut source)
from prelude.Data.IORef import newIORef  #49 (line in Coconut source)
from prelude.Data.IORef import readIORef  #49 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #50 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #50 (line in Coconut source)
from prelude.GHC.Stack import CallStack  #51 (line in Coconut source)
from prelude.GHC.Stack import SrcLoc  #51 (line in Coconut source)
from prelude.UnliftIO import timeout  #52 (line in Coconut source)
from prelude.UnliftIO import concurrently  #52 (line in Coconut source)
from prelude.tests.helpers import raised  #53 (line in Coconut source)


@do  #56 (line in Coconut source)
async def work(n: int) -> T.Any:  # (since it's run as every kind of logger)  #57 (line in Coconut source)
    await logInfo(f"working on {n}")  #58 (line in Coconut source)
    await logDebugSH({"n": n})  #59 (line in Coconut source)
    await logOther("Trace", "traced")  #60 (line in Coconut source)
    await logWarnS("db", "slow")  #61 (line in Coconut source)
    return pure(n * 2)  #62 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(work)  #56 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def without_places(text: str) -> T.List[str]:  #65 (line in Coconut source)
    return _coconut_tail_call_of(re.sub(r" @\(.*\)", "", text).splitlines)()  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(without_places)  #65 (line in Coconut source)


def test_output(capsys: T.Any, tmp_path: T.Any) -> None:  #68 (line in Coconut source)
    expected = [  #69 (line in Coconut source)
        "[Info] working on 5",  #70 (line in Coconut source)
        '[Debug] fromList [("n",5)]',  #71 (line in Coconut source)
        "[Trace] traced",  #72 (line in Coconut source)
        "[Warn#db] slow"]  #73 (line in Coconut source)
    assert unIO(runStdoutLoggingT(work(5))) == 10  #75 (line in Coconut source)
    out = capsys.readouterr().out  #76 (line in Coconut source)
    assert without_places(out) == expected  #77 (line in Coconut source)
    assert re.search(  #78 (line in Coconut source)
        r"working on 5 @\(prelude\.tests\.test_logger \S*test_logger\.\w+:\d+\)\n", out)  #79 (line in Coconut source)
    unIO(runStderrLoggingT(work(5)))  #81 (line in Coconut source)
    assert without_places(capsys.readouterr().err) == expected  #82 (line in Coconut source)
    path = str(tmp_path / "log")  #83 (line in Coconut source)
    unIO((seqM)(runFileLoggingT(path, work(5)), runFileLoggingT(path, logInfoN("again"))))  #84 (line in Coconut source)
    with open(path) as f:  #85 (line in Coconut source)
        assert without_places(f.read()) == expected + ["[Info] again",]  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_output)  #68 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def logged(m: T.Any) -> T.List[T.Any]:  #89 (line in Coconut source)
    """The levels, sources, and messages that m logs."""  #90 (line in Coconut source)

    @do  #92 (line in Coconut source)
    async def go() -> IO[T.List[T.Any]]:  #93 (line in Coconut source)
        log = await newIORef([])  #94 (line in Coconut source)
        await runLoggingT(m, lambda _, source, level, msg: atomicModifyIORef_(log, lambda old: (  #95 (line in Coconut source)
            [*old, (level, source, msg)], ())))  #96 (line in Coconut source)
        return readIORef(log)  #98 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #92 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(go())  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logged)  #89 (line in Coconut source)


def test_filtering() -> None:  #103 (line in Coconut source)
    assert logged(filterLogger(lambda _, level: level >= LevelWarn(), work(1))) == [  #104 (line in Coconut source)
        (LevelOther("Trace"), "", "traced"), (LevelWarn(), "db", "slow")]  #105 (line in Coconut source)
    assert logged(filterLogger(lambda source, _: source == "db", work(1))) == [  #107 (line in Coconut source)
        (LevelWarn(), "db", "slow"),]  #108 (line in Coconut source)
    assert unIO(runNoLoggingT(work(4))) == 8  #110 (line in Coconut source)
    assert (  #111 (line in Coconut source)
        LevelDebug()  #112 (line in Coconut source)
        < LevelInfo()  #113 (line in Coconut source)
        < LevelWarn()  #114 (line in Coconut source)
        < LevelError()  #115 (line in Coconut source)
        < LevelOther("a")  #116 (line in Coconut source)
        < LevelOther("b"))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filtering)  #103 (line in Coconut source)


def test_places() -> None:  #121 (line in Coconut source)
    lines = runIdentity(execWriterLoggingT((seqM)(logInfo("here"), logInfoN("nowhere"))))  #122 (line in Coconut source)
    assert [msg for *_, msg in lines] == ["here", "nowhere"]  #123 (line in Coconut source)
    assert (  #124 (line in Coconut source)
        lines[0][0].srcLocModule == "prelude.tests.test_logger"  #125 (line in Coconut source)
        and lines[1][0] == defaultLoc)  #126 (line in Coconut source)
    place = SrcLoc("Main", "main.coco", 3)  #128 (line in Coconut source)
    assert runIdentity(execWriterLoggingT(logInfoCS(CallStack((("f", place),)), "x"))) == [  #129 (line in Coconut source)
        (place, "", LevelInfo(), "x"),]  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_places)  #121 (line in Coconut source)


def test_in_other_transformers() -> None:  #134 (line in Coconut source)
    @do  #135 (line in Coconut source)
    async def counting() -> StateT[int, T.Any, str]:  #136 (line in Coconut source)
        await logDebugN("start")  #137 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #138 (line in Coconut source)
        n: int = await get  #139 (line in Coconut source)
        await logOtherN(LevelError(), f"n is {n}")  #140 (line in Coconut source)
        return pure("done")  #141 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(counting, None, lambda: {"StateT": lambda: StateT, "int": lambda: int, "T": lambda: T, "str": lambda: str})  #135 (line in Coconut source)


    assert logged(runStateT(counting(), 0)) == [  #143 (line in Coconut source)
        (LevelDebug(), "", "start"), (LevelError(), "", "n is 1")]  #144 (line in Coconut source)
    result, lines = runIdentity(runWriterLoggingT(runStateT(counting(), 5)))  #146 (line in Coconut source)
    assert result == ("done", 6) and len(lines) == 2  #147 (line in Coconut source)
    # and other transformers' actions inside of it
    asking = runLoggingT(  #149 (line in Coconut source)
        (bind)(ask, (lambda n: (seqM)(logInfoN(str(n)), pure(n)))), lambda *_: pure(()))  #150 (line in Coconut source)
    assert unIO(runReaderT(asking, 7)) == 7  #152 (line in Coconut source)
    failing = runLoggingT((seqM)(logInfoN("x"), throwError("no")), lambda *_: pure(()))  #153 (line in Coconut source)
    assert unIO(runExceptT(failing)).x == "no"  #154 (line in Coconut source)
    assert runIdentity(runNoLoggingT((fmap)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), lift(Identity(3))))) == 4  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_in_other_transformers)  #134 (line in Coconut source)


def test_exceptions_and_threads() -> None:  #158 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    def _coconut_lambda_0(exc: KeyError):  #160 (line in Coconut source)
        return _coconut_tail_call_of(logErrorNS)("err", str(exc))  #160 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #159 (line in Coconut source)
        lambda: {"KeyError": lambda: KeyError})  #160 (line in Coconut source)



    caught = catch(  #159 (line in Coconut source)
        (seqM)(logInfoN("trying"), liftIO(throwIO(KeyError("k")))), _coconut_lambda_0)  #160 (line in Coconut source)
    assert logged(caught) == [(LevelInfo(), "", "trying"), (LevelError(), "err", "'k'")]  #162 (line in Coconut source)
    assert logged(bracket_(logInfoN("a"), logInfoN("c"), logInfoN("b"))) == [  #163 (line in Coconut source)
        (LevelInfo(), "", x) for x in "abc"]  #164 (line in Coconut source)
    assert (  #166 (line in Coconut source)
        sorted((msg for *_, msg in logged(concurrently(logInfoN("a"), logInfoN("b")))))  #167 (line in Coconut source)
        == ["a", "b"])  #168 (line in Coconut source)
    assert logged(timeout(10**6, logInfoN("in time"))) == [(LevelInfo(), "", "in time"),]  #170 (line in Coconut source)
    from_io = (bind)(askLoggerIO,  #171 (line in Coconut source)
        (lambda logger: liftIO(logger(defaultLoc, "s", LevelInfo(), "io"))))  #172 (line in Coconut source)
    assert logged(from_io) == [(LevelInfo(), "s", "io"),]  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions_and_threads)  #158 (line in Coconut source)


def test_channels() -> None:  #177 (line in Coconut source)
    @do  #178 (line in Coconut source)
    async def go() -> IO[T.Any]:  #179 (line in Coconut source)
        chan = await newChan  #180 (line in Coconut source)
        done = await newEmptyMVar  #181 (line in Coconut source)
        await forkIO(runLoggingT(  #182 (line in Coconut source)
            unChanLoggingT(chan), lambda _, _s, _l, msg: putMVar(done, msg)))  #183 (line in Coconut source)
        await runChanLoggingT(chan, logInfoN("over there"))  #185 (line in Coconut source)
        return takeMVar(done)  #186 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #178 (line in Coconut source)


    assert unIO(go()) == "over there"  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_channels)  #177 (line in Coconut source)


def test_only_what_led_to_an_exception() -> None:  #191 (line in Coconut source)
    counted = mapM_(lambda n: logInfoN(str(n)), range(10))  #192 (line in Coconut source)
    assert logged(withChannelLogger(3, counted)) == []  #193 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    def _coconut_lambda_1(_: ValueError):  #195 (line in Coconut source)
        return _coconut_tail_call_of(logError)("failed")  #195 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"ValueError": lambda: ValueError})  #194 (line in Coconut source)



    failing = (catch)(withChannelLogger(3, (seqM)(counted, liftIO(throwIO(ValueError())))), (_coconut_lambda_1))  #194 (line in Coconut source)
    assert [msg for *_, msg in logged(failing)] == ["7", "8", "9", "failed"]  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_only_what_led_to_an_exception)  #191 (line in Coconut source)


def test_messages() -> None:  #200 (line in Coconut source)
    assert [toLogStr(x) for x in ("a", b"b", 3, 2.5)] == ["a", "b", "3", "2.5"]  #201 (line in Coconut source)
    assert (isinstance)(raised(lambda: toLogStr([])), TypeError)  #202 (line in Coconut source)
    assert logged(logOtherS("src", "Trace", "x")) == [(LevelOther("Trace"), "src", "x"),]  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_messages)  #200 (line in Coconut source)


def test_long_programs() -> None:  #206 (line in Coconut source)
    assert len(logged(mapM_(lambda n: logInfoN(str(n)), range(5000)))) == 5000  #207 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_programs)  #206 (line in Coconut source)
