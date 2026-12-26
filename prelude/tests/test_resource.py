#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x919d724a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_resource.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Monad.Trans.Resource and Data.Acquire."""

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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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

from prelude import do  #5 (line in Coconut source)
from prelude import unIO  #5 (line in Coconut source)
from prelude import IO  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import pure  #5 (line in Coconut source)
from prelude import bind  #5 (line in Coconut source)
from prelude import seqM  #5 (line in Coconut source)
from prelude import Left  #5 (line in Coconut source)
from prelude.Control.Monad.Trans.Class import lift  #6 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #7 (line in Coconut source)
from prelude.Control.Concurrent import newEmptyMVar  #8 (line in Coconut source)
from prelude.Control.Concurrent import putMVar  #8 (line in Coconut source)
from prelude.Control.Concurrent import takeMVar  #8 (line in Coconut source)
from prelude.Control.Exception import throwIO  #9 (line in Coconut source)
from prelude.Control.Exception import try_  #9 (line in Coconut source)
from prelude.Control.Monad.Catch import catch  #10 (line in Coconut source)
from prelude.Control.Monad.Catch import finally_  #10 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #11 (line in Coconut source)
from prelude.Control.Monad.State import get  #11 (line in Coconut source)
from prelude.Control.Monad.State import modify  #11 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Control.Monad.Trans.Resource")  # NOQA (every name)  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import *  # NOQA (every name)  #12 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every name)  #12 (line in Coconut source)
from prelude.Data.Acquire import Acquire  #13 (line in Coconut source)
from prelude.Data.Acquire import ReleaseEarly  #13 (line in Coconut source)
from prelude.Data.Acquire import ReleaseExceptionWith  #13 (line in Coconut source)
from prelude.Data.Acquire import ReleaseNormal  #13 (line in Coconut source)
from prelude.Data.Acquire import allocateAcquire  #13 (line in Coconut source)
from prelude.Data.Acquire import mkAcquire  #13 (line in Coconut source)
from prelude.Data.Acquire import mkAcquireType  #13 (line in Coconut source)
from prelude.Data.Acquire import with_  #13 (line in Coconut source)
from prelude.tests.helpers import raised  #23 (line in Coconut source)


def logging() -> T.Any:  #26 (line in Coconut source)
    """A list, and an action that adds to it."""  #27 (line in Coconut source)
    log: T.List[T.Any] = []  #28 (line in Coconut source)
    return log, lambda x: IO(lambda: log.append(x))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logging)  #26 (line in Coconut source)


def test_resources_are_freed() -> None:  #32 (line in Coconut source)
    log, say = logging()  #33 (line in Coconut source)

    @do  #35 (line in Coconut source)
    async def body() -> ResourceT:  #36 (line in Coconut source)
        _, a = await allocate((seqM)(say("get a"), pure(1)), lambda x: say(f"free {x}"))  #37 (line in Coconut source)
        key, _ = await allocate((seqM)(say("get b"), pure(2)), lambda x: say(f"free {x}"))  #38 (line in Coconut source)
        await register(say("registered"))  #39 (line in Coconut source)
        await release(key)  #40 (line in Coconut source)
        await release(key)  #41 (line in Coconut source)
        await liftIO(say("end"))  #42 (line in Coconut source)
        return pure(a)  #43 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(body, None, lambda: {"ResourceT": lambda: ResourceT})  #35 (line in Coconut source)


    assert unIO(runResourceT(body())) == 1  #45 (line in Coconut source)
    assert log == ["get a", "get b", "free 2", "end", "registered", "free 1"]  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_resources_are_freed)  #32 (line in Coconut source)


def test_failure() -> None:  #49 (line in Coconut source)
    log, say = logging()  #50 (line in Coconut source)
    failing = (seqM)(register(say("freed")), liftIO(throwIO(ValueError("oh no"))))  #51 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(runResourceT(failing))), ValueError) and log == [  #52 (line in Coconut source)
        "freed",]  #53 (line in Coconut source)
    # freeing goes on after a failure, which is reported at the end
    bad = (  #56 (line in Coconut source)
        (seqM)(  #59 (line in Coconut source)
        (seqM)(  #58 (line in Coconut source)
        register(say("last")),  #57 (line in Coconut source)
        register(throwIO(KeyError("a")))),  #58 (line in Coconut source)
        register(throwIO(KeyError("b")))))  #59 (line in Coconut source)
    e: T.Any = raised(lambda: unIO(runResourceT(bad)))  #61 (line in Coconut source)
    assert (isinstance)(e, ResourceCleanupException) and log == ["freed", "last"]  #62 (line in Coconut source)
    assert (e.rceOriginalException, repr(e.rceFirstCleanupException)) == (  #63 (line in Coconut source)
        nothing, "KeyError('b')")  #64 (line in Coconut source)
    assert [repr(x) for x in e.rceOtherCleanupExceptions] == ["KeyError('a')",]  #66 (line in Coconut source)
    also: T.Any = raised(  #67 (line in Coconut source)
        lambda: unIO(runResourceT((seqM)(bad, liftIO(throwIO(ValueError("c")))))))  #68 (line in Coconut source)
    assert repr(also.rceOriginalException) == "Just(x=ValueError('c'))"  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failure)  #49 (line in Coconut source)


def test_unprotect() -> None:  #73 (line in Coconut source)
    log, say = logging()  #74 (line in Coconut source)
    free = unIO(runResourceT((bind)(register(say("freed")), unprotect)))  #75 (line in Coconut source)
    assert log == []  #76 (line in Coconut source)
    unIO(free.x)  #77 (line in Coconut source)
    assert log == ["freed",] and unIO(runResourceT(pure(3))) == 3  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unprotect)  #73 (line in Coconut source)


def test_in_a_stack() -> None:  #81 (line in Coconut source)
    log, say = logging()  #82 (line in Coconut source)
    # over and under another transformer
    over = (seqM)((seqM)(register(say("freed")), modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), get)  #84 (line in Coconut source)
    assert unIO(runResourceT(runStateT(over, 1))) == (2, 2) and log == ["freed",]  #85 (line in Coconut source)
    under = (seqM)(register(say("freed again")), lift(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))))  #86 (line in Coconut source)
    assert unIO(runStateT(runResourceT(under), 1))[1] == 2 and log == [  #87 (line in Coconut source)
        "freed", "freed again"]  #88 (line in Coconut source)
    caught = catch(  #90 (line in Coconut source)
        (seqM)(register(say("c")), liftIO(throwIO(ValueError("x")))), lambda e: pure(str(e)))  #91 (line in Coconut source)
    assert unIO(runResourceT(finally_(caught, liftIO(say("finally"))))) == "x"  #93 (line in Coconut source)
    assert log == ["freed", "freed again", "finally", "c"]  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_in_a_stack)  #81 (line in Coconut source)


def test_threads() -> None:  #97 (line in Coconut source)
    log, say = logging()  #98 (line in Coconut source)
    going = unIO(newEmptyMVar)  #99 (line in Coconut source)
    done = unIO(newEmptyMVar)  #100 (line in Coconut source)

    @do  #102 (line in Coconut source)
    async def body() -> ResourceT:  #103 (line in Coconut source)
        await register((seqM)(say("freed"), putMVar(done, ())))  #104 (line in Coconut source)
        return resourceForkIO(liftIO((seqM)(takeMVar(going), say("thread"))))  #105 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(body, None, lambda: {"ResourceT": lambda: ResourceT})  #102 (line in Coconut source)


    unIO(runResourceT(body()))  #107 (line in Coconut source)
    # the thread still has them
    assert log == []  #109 (line in Coconut source)
    unIO((seqM)(putMVar(going, ()), takeMVar(done)))  #110 (line in Coconut source)
    assert log == ["thread", "freed"]  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_threads)  #97 (line in Coconut source)


def test_internal_state() -> None:  #114 (line in Coconut source)
    log, say = logging()  #115 (line in Coconut source)
    state = unIO(createInternalState)  #116 (line in Coconut source)
    unIO(runInternalState(register(say("freed")), state))  #117 (line in Coconut source)
    assert log == []  #118 (line in Coconut source)
    unIO(closeInternalState(state))  #119 (line in Coconut source)
    assert log == ["freed",]  #120 (line in Coconut source)
    assert (  #121 (line in Coconut source)
        (isinstance)(  #123 (line in Coconut source)
        raised(lambda: unIO(runInternalState(register(say("x")), state))),  #122 (line in Coconut source)
        InvalidAccess))  #123 (line in Coconut source)
    assert (  #125 (line in Coconut source)
        unIO(  #126 (line in Coconut source)
            runResourceT(  #127 (line in Coconut source)
                joinResourceT(  #128 (line in Coconut source)
                    (seqM)(  #130 (line in Coconut source)
                    register(say("outer")),  #129 (line in Coconut source)
                    lift((seqM)(register(say("inner")), pure(1)))))))  #130 (line in Coconut source)
        == 1)  #134 (line in Coconut source)
    assert log == ["freed", "inner", "outer"]  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_internal_state)  #114 (line in Coconut source)


def test_acquire() -> None:  #139 (line in Coconut source)
    log, say = logging()  #140 (line in Coconut source)

    @_coconut_tco  #142 (line in Coconut source)
    def thing(name: str) -> Acquire[str]:  #142 (line in Coconut source)
        return _coconut_tail_call_of(mkAcquireType)((seqM)(say(name), IO.__pure__(name)), lambda x, why: say((x, why)))  #143 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(thing, None, lambda: {"str": lambda: str, "Acquire": lambda: Acquire})  #142 (line in Coconut source)


    @do  #145 (line in Coconut source)
    async def both() -> Acquire[str]:  #146 (line in Coconut source)
        a = await thing("a")  #147 (line in Coconut source)
        b = await mkAcquire((seqM)(say("b"), IO.__pure__("b")), lambda x: say("free " + x))  #148 (line in Coconut source)
        c = await liftIO(IO.__pure__("c"))  #149 (line in Coconut source)
        return pure(a + b + c)  #150 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"Acquire": lambda: Acquire, "str": lambda: str})  #145 (line in Coconut source)


    assert unIO(with_(both(), lambda x: (seqM)(say(x), pure(len(x))))) == 3  #152 (line in Coconut source)
    assert log == ["a", "b", "abc", "free b", ("a", ReleaseNormal())]  #153 (line in Coconut source)
    error = ValueError("oh no")  #154 (line in Coconut source)
    assert unIO(try_(with_(both(), lambda _: throwIO(error)))) == Left(error)  #155 (line in Coconut source)
    assert log[-2:] == ["free b", ("a", ReleaseExceptionWith(error))]  #156 (line in Coconut source)
    # what was acquired first is freed if the second one fails
    assert (  #158 (line in Coconut source)
        unIO(try_(with_(thing("a").__bind__(lambda _: liftIO(throwIO(error))), pure)))  #159 (line in Coconut source)
        == Left(error))  #160 (line in Coconut source)
    assert log[-1] == ("a", ReleaseExceptionWith(error))  #162 (line in Coconut source)

    @do  #164 (line in Coconut source)
    async def body() -> ResourceT:  #165 (line in Coconut source)
        key, a = await allocateAcquire(both())  #166 (line in Coconut source)
        await release(key)  #167 (line in Coconut source)
        return pure(a)  #168 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(body, None, lambda: {"ResourceT": lambda: ResourceT})  #164 (line in Coconut source)


    assert unIO(runResourceT(body())) == "abc" and log[-1] == ("a", ReleaseEarly())  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_acquire)  #139 (line in Coconut source)
