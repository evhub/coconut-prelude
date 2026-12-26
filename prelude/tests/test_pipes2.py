#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa9a74a7f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_pipes2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Pipes.Lift, Pipes.Core, Control.Monad.Morph, and the rest of Pipes."""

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

import prelude.Pipes.Prelude as P  #5 (line in Coconut source)
from prelude import Just  #6 (line in Coconut source)
from prelude import nothing  #6 (line in Coconut source)
from prelude import Left  #6 (line in Coconut source)
from prelude import Right  #6 (line in Coconut source)
from prelude import IO  #6 (line in Coconut source)
from prelude import unIO  #6 (line in Coconut source)
from prelude import pure  #6 (line in Coconut source)
from prelude import bind  #6 (line in Coconut source)
from prelude import seqM  #6 (line in Coconut source)
from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #8 (line in Coconut source)
from prelude.Control.Monad.Morph import hoist  #9 (line in Coconut source)
from prelude.Control.Monad.Morph import generalize  #9 (line in Coconut source)
from prelude.Control.Monad.Morph import squash  #9 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import ask  #10 (line in Coconut source)
from prelude.Control.Monad.State.Class import get  #11 (line in Coconut source)
from prelude.Control.Monad.State.Class import put  #11 (line in Coconut source)
from prelude.Control.Monad.State.Class import modify  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import MaybeT  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #14 (line in Coconut source)
from prelude.Control.Monad.Writer.Class import tell  #15 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #16 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #16 (line in Coconut source)
from prelude.Data.IORef import newIORef  #17 (line in Coconut source)
from prelude.Data.IORef import readIORef  #17 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #17 (line in Coconut source)
from prelude.Pipes import Pipe  #18 (line in Coconut source)
from prelude.Pipes import Producer  #18 (line in Coconut source)
from prelude.Pipes import ListT  #18 (line in Coconut source)
from prelude.Pipes import await_  #18 (line in Coconut source)
from prelude.Pipes import each  #18 (line in Coconut source)
from prelude.Pipes import yield_  #18 (line in Coconut source)
from prelude.Pipes import lift  #18 (line in Coconut source)
from prelude.Pipes import runEffect  #18 (line in Coconut source)
from prelude.Pipes import request  #18 (line in Coconut source)
from prelude.Pipes import respond  #18 (line in Coconut source)
from prelude.Pipes import toListT  #18 (line in Coconut source)
from prelude.Pipes import every  #18 (line in Coconut source)
from prelude.Pipes import discard  #18 (line in Coconut source)
from prelude.Pipes import _coconut_op_U3e_U2d_U3e  #18 (line in Coconut source)
from prelude.Pipes import _coconut_op_U3c_U7e  #18 (line in Coconut source)
from prelude.Pipes import _coconut_op_U7e_U3c  #18 (line in Coconut source)
from prelude.Pipes import _coconut_op_U3e_U3e_U7e  #18 (line in Coconut source)
from prelude.Pipes.Core import push  #37 (line in Coconut source)
from prelude.Pipes.Core import pull  #37 (line in Coconut source)
from prelude.Pipes.Core import reflect  #37 (line in Coconut source)
from prelude.Pipes.Core import feedRequests  #37 (line in Coconut source)
from prelude.Pipes.Core import _coconut_op_U3e_U2b_U3e  #37 (line in Coconut source)
from prelude.Pipes.Core import _coconut_op_U3e_U7e_U3e  #37 (line in Coconut source)
from prelude.Pipes.Core import _coconut_op_U2f_U3e_U2f  #37 (line in Coconut source)
from prelude.Pipes.Lift import runStateP  #46 (line in Coconut source)
from prelude.Pipes.Lift import evalStateP  #46 (line in Coconut source)
from prelude.Pipes.Lift import execStateP  #46 (line in Coconut source)
from prelude.Pipes.Lift import stateP  #46 (line in Coconut source)
from prelude.Pipes.Lift import runReaderP  #46 (line in Coconut source)
from prelude.Pipes.Lift import readerP  #46 (line in Coconut source)
from prelude.Pipes.Lift import runWriterP  #46 (line in Coconut source)
from prelude.Pipes.Lift import execWriterP  #46 (line in Coconut source)
from prelude.Pipes.Lift import writerP  #46 (line in Coconut source)
from prelude.Pipes.Lift import runRWSP  #46 (line in Coconut source)
from prelude.Pipes.Lift import runMaybeP  #46 (line in Coconut source)
from prelude.Pipes.Lift import maybeP  #46 (line in Coconut source)
from prelude.Pipes.Lift import runExceptP  #46 (line in Coconut source)
from prelude.Pipes.Lift import exceptP  #46 (line in Coconut source)
from prelude.Pipes.Lift import catchError  #46 (line in Coconut source)


def collect(p: T.Any) -> T.List[T.Any]:  #65 (line in Coconut source)
    return list(P.toList(p))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #65 (line in Coconut source)


@do  #68 (line in Coconut source)
async def numbered() -> Pipe[T.Any, T.Any, T.Never]:  #69 (line in Coconut source)
    x = await await_  #70 (line in Coconut source)
    n = await lift(get)  #71 (line in Coconut source)
    await lift(put(n + 1))  #72 (line in Coconut source)
    await yield_((n, x))  #73 (line in Coconut source)
    return numbered()  #74 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(numbered)  #68 (line in Coconut source)


def test_state() -> None:  #77 (line in Coconut source)
    assert collect((_coconut_op_U3e_U2d_U3e)(each("abc"), evalStateP(0, numbered()))) == [  #78 (line in Coconut source)
        (0, "a"), (1, "b"), (2, "c")]  #79 (line in Coconut source)
    counted = runStateP(5, (_coconut_op_U3e_U2d_U3e)(each("ab"), numbered()))  #81 (line in Coconut source)
    assert unIO(P.toListM_(counted)) == ([(5, "a"), (6, "b")], ((), 7))  #82 (line in Coconut source)
    assert unIO(runEffect(execStateP(1, lift(modify((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))))))) == 10  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_state)  #77 (line in Coconut source)


def test_state_is_stack_safe() -> None:  #86 (line in Coconut source)
    assert (  #87 (line in Coconut source)
        collect((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(each(range(5000)), evalStateP(0, numbered())), P.map(_coconut.operator.itemgetter((0)))))  #88 (line in Coconut source)
        == list(range(5000)))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_state_is_stack_safe)  #86 (line in Coconut source)


def test_opposites() -> None:  #93 (line in Coconut source)
    twice = stateP(lambda s: (bind)(yield_(s), (lambda _: pure(("done", s * 2)))))  #94 (line in Coconut source)
    assert unIO(P.toListM_(runStateP(4, twice))) == ([4,], ("done", 8))  #95 (line in Coconut source)
    assert unIO(P.toListM_(runReaderP(3, readerP(yield_)))) == ([3,], ())  #96 (line in Coconut source)
    assert unIO(P.toListM_(runWriterP(writerP((seqM)(yield_(1), pure(("r", [2,]))))))) == ([1,]  #97 (line in Coconut source)
        , ("r", [2,]))  #98 (line in Coconut source)
    assert unIO(P.toListM_(runMaybeP(maybeP((seqM)(yield_(1), pure(nothing)))))) == ([1,]  #100 (line in Coconut source)
        , nothing)  #101 (line in Coconut source)
    assert unIO(P.toListM_(runExceptP(exceptP((seqM)(yield_(1), pure(Left("e"))))))) == ([1,]  #103 (line in Coconut source)
        , Left("e"))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_opposites)  #93 (line in Coconut source)


def test_reader_writer() -> None:  #108 (line in Coconut source)
    asked = (bind)(await_, (lambda x: (bind)(lift(ask), (lambda n: yield_(x + n)))))  #109 (line in Coconut source)
    assert collect((_coconut_op_U3e_U2d_U3e)(each([1,]), runReaderP(10, asked))) == [11,]  #110 (line in Coconut source)
    logged = (seqM)((seqM)(lift(tell(["a",])), yield_(1)), lift(tell(["b",])))  #111 (line in Coconut source)
    assert unIO(P.toListM_(execWriterP(logged))) == ([1,], ["a", "b"])  #112 (line in Coconut source)
    both = (bind)(lift(ask),  #113 (line in Coconut source)
        (lambda env: (seqM)((seqM)(lift(put(env + 1)), yield_(env)), lift(tell([env,])))))  #114 (line in Coconut source)
    assert unIO(P.toListM_(runRWSP(1, 0, both))) == ([1,], ((), 2, [1,]))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reader_writer)  #108 (line in Coconut source)


def test_errors() -> None:  #119 (line in Coconut source)
    failing = (seqM)((seqM)(yield_(1), lift(throwError("bad"))), yield_(2))  #120 (line in Coconut source)
    assert unIO(P.toListM_(runExceptP(failing))) == ([1,], Left("bad"))  #121 (line in Coconut source)
    assert unIO(P.toListM_(runExceptP(catchError(failing, lambda err: yield_(err))))) == (  #122 (line in Coconut source)
        [1, "bad"], Right(()))  #123 (line in Coconut source)
    stopping = (seqM)((seqM)(yield_(1), lift(MaybeT(pure(nothing)))), yield_(2))  #125 (line in Coconut source)
    assert unIO(P.toListM_(runMaybeP(stopping))) == ([1,], nothing)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #119 (line in Coconut source)


def test_hoist() -> None:  #129 (line in Coconut source)
    ref = unIO(newIORef(0))  #130 (line in Coconut source)
    produced = (seqM)(lift(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), yield_("x"))  #131 (line in Coconut source)
    with_state = runEffect((_coconut_op_U3e_U2d_U3e)(hoist(lift, produced), P.drain))  #132 (line in Coconut source)
    assert unIO(runStateT(with_state, "s")) == ((), "s")  #133 (line in Coconut source)
    assert unIO(readIORef(ref)) == 1  #134 (line in Coconut source)
    counter = StateT(lambda s: Identity((s, s + 1)))  #135 (line in Coconut source)
    assert unIO(runStateT(hoist(generalize, counter), 1)) == (1, 2)  #136 (line in Coconut source)
    nested = MaybeT(MaybeT(pure(Just(Just(3)))))  #137 (line in Coconut source)
    assert unIO(runMaybeT(squash(nested))) == Just(3)  #138 (line in Coconut source)
    assert (  #139 (line in Coconut source)
        runIdentity(runExceptT(hoist(lambda m: Identity(unIO(m)), exceptAction()))) == Left(1))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hoist)  #129 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def exceptAction() -> T.Any:  #144 (line in Coconut source)
    from prelude.Control.Monad.Trans.Except import ExceptT  #145 (line in Coconut source)
    return _coconut_tail_call_of(ExceptT)(IO(lambda: Left(1)))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptAction)  #144 (line in Coconut source)


def test_list_t() -> None:  #149 (line in Coconut source)
    assert collect(every(toListT(MaybeT(pure(Just(1)))))) == [1,]  #150 (line in Coconut source)
    assert collect(every(toListT(MaybeT(pure(nothing))))) == []  #151 (line in Coconut source)
    assert collect((_coconut_op_U3e_U2d_U3e)(each([1, 2]), P.loop(lambda x: ListT(each([x, x * 10]))))) == [  #152 (line in Coconut source)
        1, 10, 2, 20]  #153 (line in Coconut source)
    assert collect((_coconut_op_U3e_U2d_U3e)(each([1, 2]), P.seq)) == [1, 2]  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_list_t)  #149 (line in Coconut source)


def test_flipped_operators() -> None:  #158 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    def _coconut_lambda_0(x: int):  #159 (line in Coconut source)
        return _coconut_tail_call_of(each)([x, x + 1])  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int})  #159 (line in Coconut source)



    assert collect(((_coconut_op_U3c_U7e)(yield_, (_coconut_lambda_0)))(1)) == [1, 2]  #159 (line in Coconut source)
    doubled = ((bind)(await_, (lambda x: yield_(x * 2))))  #160 (line in Coconut source)
    assert collect((_coconut_op_U3e_U2d_U3e)(each([5, 6]), ((_coconut_op_U7e_U3c)(doubled, ((bind)(await_, (lambda x: pure(x + 1)))))))) == [12,]  #161 (line in Coconut source)
    assert collect(((_coconut_op_U2f_U3e_U2f)(each, (lambda x: each([x, x]))))([1, 2])) == [1, 1, 2, 2]  #164 (line in Coconut source)
    assert unIO(runEffect(lift(discard(1)))) == ()  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_flipped_operators)  #158 (line in Coconut source)


@do  #168 (line in Coconut source)
async def server(req: int) -> Producer[int, T.Never]:  #169 (line in Coconut source)
    again = await respond(req * 2)  #170 (line in Coconut source)
    return server(again)  #171 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(server)  #168 (line in Coconut source)


@do  #174 (line in Coconut source)
async def client(n: int) -> Producer[int, T.Any]:  #175 (line in Coconut source)
    a = await request(n)  #176 (line in Coconut source)
    b = await request(a + 1)  #177 (line in Coconut source)
    return pure((a, b))  #178 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(client)  #174 (line in Coconut source)


def test_core() -> None:  #181 (line in Coconut source)
    assert unIO(runEffect(((_coconut_op_U3e_U2b_U3e)(server, client))(5))) == (10, 22)  #182 (line in Coconut source)
    assert unIO(runEffect(((_coconut_op_U3e_U2b_U3e)((_coconut_op_U3e_U2b_U3e)(server, pull), client))(5))) == (10, 22)  #183 (line in Coconut source)
    assert unIO(runEffect(feedRequests(lambda x: pure(x * 3), client(1)))) == (3, 12)  #184 (line in Coconut source)
    assert unIO(runEffect((_coconut_op_U3e_U3e_U7e)(reflect(client(5)), (lambda x: reflect(server(x)))))) == (10, 22)  #185 (line in Coconut source)
    assert (  #186 (line in Coconut source)
        unIO(runEffect(((_coconut_op_U3e_U7e_U3e)((_coconut_op_U3e_U7e_U3e)(reflected_client, push), (lambda x: reflect(server(x)))))(5)))  #187 (line in Coconut source)
        == (10, 22))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_core)  #181 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def reflected_client(n: int) -> T.Any:  #192 (line in Coconut source)
    return _coconut_tail_call_of(reflect)(client(n))  #192 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflected_client)  #192 (line in Coconut source)
