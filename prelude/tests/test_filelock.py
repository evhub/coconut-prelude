#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x31eb510a

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../prelude-source/tests/test_filelock.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of System.FileLock, and of cleaning up after a function that raises."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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

import pytest  #5 (line in Coconut source)

from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #10 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #11 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait  #11 (line in Coconut source)
from prelude.Control.Concurrent.Async import poll  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar_  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVarMasked  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVarMasked_  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryReadMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import withMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import withMVarMasked  #12 (line in Coconut source)
from prelude.Control.Exception import bracket  #23 (line in Coconut source)
from prelude.Control.Exception import bracketOnError  #23 (line in Coconut source)
from prelude.Control.Monad.Reader import ReaderT  #24 (line in Coconut source)
from prelude.Control.Monad.Reader import runReaderT  #24 (line in Coconut source)
from prelude.Control.Monad.State import StateT  #25 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #25 (line in Coconut source)
from prelude.Data.Pool import defaultPoolConfig  #26 (line in Coconut source)
from prelude.Data.Pool import newPool  #26 (line in Coconut source)
from prelude.Data.Pool import withResource  #26 (line in Coconut source)
from prelude.System.FileLock import Exclusive  #27 (line in Coconut source)
from prelude.System.FileLock import Shared  #27 (line in Coconut source)
from prelude.System.FileLock import lockFile  #27 (line in Coconut source)
from prelude.System.FileLock import tryLockFile  #27 (line in Coconut source)
from prelude.System.FileLock import unlockFile  #27 (line in Coconut source)
from prelude.System.FileLock import withFileLock  #27 (line in Coconut source)
from prelude.System.FileLock import withTryFileLock  #27 (line in Coconut source)
from prelude.tests.helpers import raised  #30 (line in Coconut source)
import prelude.Control.Monad.Catch as Catch  #31 (line in Coconut source)


def test_exclusive_locks(tmp_path: T.Any) -> None:  #34 (line in Coconut source)
    path = str(tmp_path / "lock")  #35 (line in Coconut source)

    @do  #37 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T, "bool": lambda: not TYPE_CHECKING and bool})  #38 (line in Coconut source)
    async def locking() -> IO[T.List[bool]]:  #38 (line in Coconut source)
        lock = await lockFile(path, Exclusive())  #39 (line in Coconut source)
        second = await tryLockFile(path, Exclusive())  #40 (line in Coconut source)
        shared = await tryLockFile(path, Shared())  #41 (line in Coconut source)
        await unlockFile(lock)  #42 (line in Coconut source)
        await unlockFile(lock)  #43 (line in Coconut source)
        third = await withTryFileLock(  #44 (line in Coconut source)
            path, Exclusive(), lambda _: tryLockFile(path, Shared()))  #45 (line in Coconut source)
        return IO.__pure__(  #47 (line in Coconut source)
            [second == nothing, shared == nothing, third == Just(nothing)])  #48 (line in Coconut source)


    assert unIO(locking()) == [True, True, True]  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exclusive_locks)  #34 (line in Coconut source)


def test_shared_locks(tmp_path: T.Any) -> None:  #54 (line in Coconut source)
    path = str(tmp_path / "lock")  #55 (line in Coconut source)
    inside: IO[Maybe[Maybe[Unit]]] = withTryFileLock(path, Shared(), lambda _: (  #56 (line in Coconut source)
        withTryFileLock(path, Exclusive(), lambda _: IO.__pure__(()))))  #57 (line in Coconut source)
    assert unIO(withFileLock(path, Shared(), lambda _: inside)) == Just(nothing)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shared_locks)  #54 (line in Coconut source)


def test_waiting_for_a_lock(tmp_path: T.Any) -> None:  #62 (line in Coconut source)
    path = str(tmp_path / "lock")  #63 (line in Coconut source)

    @do  #65 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "bool": lambda: not TYPE_CHECKING and bool, "int": lambda: not TYPE_CHECKING and int})  #66 (line in Coconut source)
    async def waiting() -> IO[(_coconut.typing.Tuple[bool, int])]:  #66 (line in Coconut source)
        lock = await lockFile(path, Exclusive())  #67 (line in Coconut source)
        return withAsync(  #68 (line in Coconut source)
            withFileLock(path, Exclusive(), lambda _: IO.__pure__(1)), _coconut_partial(then, lock))  #69 (line in Coconut source)


    @do  #72 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "bool": lambda: not TYPE_CHECKING and bool, "int": lambda: not TYPE_CHECKING and int})  #73 (line in Coconut source)
    async def then(lock: T.Any, other: T.Any) -> IO[(_coconut.typing.Tuple[bool, int])]:  #73 (line in Coconut source)
        await threadDelay(50000)  #74 (line in Coconut source)
        before = await poll(other)  #75 (line in Coconut source)
        await unlockFile(lock)  #76 (line in Coconut source)
        after = await wait(other)  #77 (line in Coconut source)
        return IO.__pure__((before == nothing, after))  #78 (line in Coconut source)


    assert unIO(waiting()) == (True, 1)  #80 (line in Coconut source)
    # it's let go of if there's an exception too
    assert ((_coconut.isinstance)(  #82 (line in Coconut source)
        raised(lambda: unIO(withFileLock(path, Exclusive(), _fails))),  #83 (line in Coconut source)
        ZeroDivisionError))  #84 (line in Coconut source)
    assert unIO(withTryFileLock(path, Exclusive(), lambda _: IO.__pure__(2))) == Just(2)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_waiting_for_a_lock)  #62 (line in Coconut source)


def _fails(_: T.Any) -> T.Any:  #89 (line in Coconut source)
    return 1 // 0  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fails)  #89 (line in Coconut source)


@pytest.mark.parametrize("func", [  #92 (line in Coconut source)
    modifyMVar,  #93 (line in Coconut source)
    modifyMVar_,  #94 (line in Coconut source)
    withMVar,  #95 (line in Coconut source)
    modifyMVarMasked,  #96 (line in Coconut source)
    modifyMVarMasked_,  #97 (line in Coconut source)
    withMVarMasked])  #98 (line in Coconut source)
@_coconut_lazy_annotated  #100 (line in Coconut source)
def test_an_mvar_keeps_its_value(func: T.Any) -> None:  #100 (line in Coconut source)
    """Even if the function raises when it's called, not when its action is run."""  #101 (line in Coconut source)
    mvar: MVar[int] = unIO(newMVar(1))  #102 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(func(mvar, _fails))), ZeroDivisionError)  #103 (line in Coconut source)
    assert unIO(tryReadMVar(mvar)) == Just(1)  #104 (line in Coconut source)



def test_brackets_release() -> None:  #107 (line in Coconut source)
    log: T.List[str] = []  #108 (line in Coconut source)

    @_coconut_tco  #110 (line in Coconut source)
    def note(x: str) -> IO[None]:  #110 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: log.append(x))  #110 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(note, None, lambda: {"str": lambda: str, "IO": lambda: IO})  #110 (line in Coconut source)


    def using(run: T.Any, func: T.Any) -> T.List[str]:  #112 (line in Coconut source)
        log.clear()  # NOQA (what the test records)  #113 (line in Coconut source)
        assert ((_coconut.isinstance)(  #114 (line in Coconut source)
            raised(  #115 (line in Coconut source)
                lambda: unIO(run(func(note("acquired"), lambda _: note("released"), _fails)))),  #116 (line in Coconut source)
            ZeroDivisionError))  #118 (line in Coconut source)
        return list(log)  #120 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(using, None, lambda: {"T": lambda: T, "str": lambda: str})  #112 (line in Coconut source)


    lifted = lambda func: lambda acquire, release, use: func(  #122 (line in Coconut source)
        ReaderT(lambda _: acquire), lambda x: ReaderT(lambda _: release(x)), use)  #123 (line in Coconut source)
    stateful = lambda func: lambda acquire, release, use: func(  #125 (line in Coconut source)
        StateT(lambda s: acquire.__fmap__(lambda x: (x, s))),  #126 (line in Coconut source)
        lambda x: StateT(  #127 (line in Coconut source)
            lambda s: release(x).__fmap__(lambda y: (y, s))),  #128 (line in Coconut source)
        use)  #130 (line in Coconut source)
    assert [  #132 (line in Coconut source)
        using(ident, bracket),  #133 (line in Coconut source)
        using(ident, bracketOnError),  #134 (line in Coconut source)
        using(ident, Catch.bracket),  #135 (line in Coconut source)
        using(_coconut_complex_partial(runReaderT, {1: 0}, 2, ()), lifted(Catch.bracket)),  #136 (line in Coconut source)
        using(_coconut_complex_partial(runStateT, {1: 0}, 2, ()), stateful(Catch.bracket))  #137 (line in Coconut source)
        ] == [["acquired", "released"],] * 5  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_brackets_release)  #107 (line in Coconut source)


def test_a_pool_destroys_the_resource() -> None:  #141 (line in Coconut source)
    log: T.List[str] = []  #142 (line in Coconut source)
    pool = unIO(newPool(defaultPoolConfig(  #143 (line in Coconut source)
        IO(lambda: 1), lambda _: IO(lambda: log.append("destroyed")), 60, 1)))  #144 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(withResource(pool, _fails))), ZeroDivisionError)  #146 (line in Coconut source)
    assert log == ["destroyed",]  #147 (line in Coconut source)
    assert unIO(withResource(pool, IO.__pure__)) == 1  #148 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_pool_destroys_the_resource)  #141 (line in Coconut source)
