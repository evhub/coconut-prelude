#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x653e95e9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_transformers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the monad transformers (Control.Monad.Trans.*)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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

from prelude.base.types import Just  #5 (line in Coconut source)
from prelude.base.types import nothing  #5 (line in Coconut source)
from prelude.base.types import Right  #5 (line in Coconut source)
from prelude.base.types import Left  #5 (line in Coconut source)
from prelude.base.classes import fmap  #6 (line in Coconut source)
from prelude.base.classes import fmapConstFlipped  #6 (line in Coconut source)
from prelude.base.classes import pure  #6 (line in Coconut source)
from prelude.base.classes import asTypeOf  #6 (line in Coconut source)
from prelude.base.classes import empty  #6 (line in Coconut source)
from prelude.base.classes import mempty  #6 (line in Coconut source)
from prelude.base.classes import seqM  #6 (line in Coconut source)
from prelude.base.foldable import mapM_  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import unIO  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
import prelude.Control.Monad.Reader as Reader  #12 (line in Coconut source)
import prelude.Control.Monad.State as State  #13 (line in Coconut source)
import prelude.Control.Monad.Writer as Writer  #14 (line in Coconut source)
from prelude.Control.Monad.Trans import lift as tlift  #15 (line in Coconut source)
from prelude.Control.Monad.Trans import liftIO  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.State import execStateT  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.State import get  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.State import put  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.State import modify  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.State import gets  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #25 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import hoistMaybe  #25 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import maybeToExceptT  #25 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import throwE  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import catchE  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import tryE  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import withExceptT  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #33 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ask  #33 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import asks  #33 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import local  #33 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  #34 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import execWriterT  #34 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import tell  #34 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import listen  #34 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import censor  #34 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #41 (line in Coconut source)
from prelude.Control.Monad.RWS import evalRWST  #42 (line in Coconut source)
from prelude.Control.Monad.RWS import rws  #42 (line in Coconut source)
import prelude.Control.Monad.Catch.Pure as CatchPure  #43 (line in Coconut source)
from prelude.Control.Monad.Catch.Pure import runCatchT  #44 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #45 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #45 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #45 (line in Coconut source)


def _logger() -> (_coconut.typing.Tuple[T.List[T.Any], _coconut.typing.Callable[[T.Any], IO]]):  #48 (line in Coconut source)
    log: T.List[T.Any] = []  #49 (line in Coconut source)
    return log, (lambda x: IO(lambda: log.append(x) or ()))  # NOQA (test logging)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logger)  #48 (line in Coconut source)


def test_statet_io() -> None:  #53 (line in Coconut source)
    log, record = _logger()  #54 (line in Coconut source)
    counter = (_coconut_op_U3e_U3e_U3e_U3d)(get, (lambda n: (_coconut_op_U3e_U3e_U3e)(tlift(record(n)), put(n + 1))))  #55 (line in Coconut source)
    assert unIO(runStateT((_coconut_op_U3e_U3e_U3e)(counter, counter), 0)) == ((), 2)  #56 (line in Coconut source)
    assert log == [0, 1]  #57 (line in Coconut source)
    assert unIO(evalStateT(gets((_coconut_complex_partial(_coconut.operator.mul, {1: 3}, 2, ()))), 2)) == 6  #58 (line in Coconut source)
    assert unIO(execStateT(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), 2)) == 3  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_statet_io)  #53 (line in Coconut source)


def test_statet_stack_safe() -> None:  #62 (line in Coconut source)
    assert unIO(runStateT(mapM_(lambda _: modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), range(10000)), 0)) == ((), 10000)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_statet_stack_safe)  #62 (line in Coconut source)


def test_statet_other_monads() -> None:  #66 (line in Coconut source)
    assert (asTypeOf)(runStateT((_coconut_op_U3e_U3e_U3e_U3d)(get, (lambda n: put(n * 2))), 5), Just(None)) == Just(  #67 (line in Coconut source)
        ((), 10))  #68 (line in Coconut source)
    nondet = (_coconut_op_U3e_U3e_U3e_U3d)(tlift([1, 2]), (lambda x: (_coconut_op_U3e_U3e_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))), pure(x))))  #70 (line in Coconut source)
    assert (asTypeOf)(runStateT(nondet, 10), []) == [(1, 11), (2, 12)]  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_statet_other_monads)  #66 (line in Coconut source)


def test_plain_actions_in_transformers() -> None:  #74 (line in Coconut source)
    # as in mtl, the modify and tell of State and Writer work in anything over StateT and WriterT
    assert (  #76 (line in Coconut source)
        runStateT((_coconut_op_U3e_U3e_U3e_U3d)(tlift(Just(3)), (lambda x: (fmapConstFlipped)(State.modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))), x))), 1)  #77 (line in Coconut source)
        == Just((3, 4)))  #78 (line in Coconut source)
    assert (  #80 (line in Coconut source)
        (asTypeOf)(runStateT(runExceptT((_coconut_op_U3e_U3e_U3e)(State.modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), State.get)), 1), Just(None))  #81 (line in Coconut source)
        == Just((Right(2), 2)))  #82 (line in Coconut source)
    assert runWriterT((_coconut_op_U3e_U3e_U3e_U3d)(tlift(Just(3)), (lambda x: Writer.tell([x,])))) == Just(((), [3,]))  #84 (line in Coconut source)
    assert runReaderT((_coconut_op_U3e_U3e_U3e_U3d)(tlift(Just(3)), (lambda x: Reader.asks((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))))), 1) == Just(4)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_plain_actions_in_transformers)  #74 (line in Coconut source)


def test_maybet() -> None:  #88 (line in Coconut source)
    log, record = _logger()  #89 (line in Coconut source)
    safe = (lambda x: hoistMaybe(Just(x) if x > 0 else nothing))  #90 (line in Coconut source)
    assert (  #91 (line in Coconut source)
        unIO(runMaybeT((_coconut_op_U3e_U3e_U3e_U3d)(safe(1), (lambda x: (_coconut_op_U3e_U3e_U3e)(liftIO(record(x)), safe(x - 1)))))) == nothing)  #92 (line in Coconut source)
    assert log == [1,]  #94 (line in Coconut source)
    assert unIO(runMaybeT((_coconut_op_U3c_U7c_U3e)(safe(0), safe(5)))) == Just(5)  #95 (line in Coconut source)
    assert unIO(runExceptT(maybeToExceptT("none", safe(0)))) == Left("none")  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_maybet)  #88 (line in Coconut source)


def test_exceptt() -> None:  #99 (line in Coconut source)
    handled = (catchE)(throwE("bad"), (lambda e: pure(len(e))))  #100 (line in Coconut source)
    assert unIO(runExceptT(handled)) == Right(3)  #101 (line in Coconut source)
    assert unIO(runExceptT((_coconut_op_U3e_U3e_U3e_U3d)(pure(1), (lambda x: (_coconut_op_U3e_U3e_U3e)(throwE("err"), pure(x)))))) == Left("err")  #102 (line in Coconut source)
    assert unIO(runExceptT(tryE(throwE("e")))) == Right(Left("e"))  #103 (line in Coconut source)
    assert unIO(runExceptT(withExceptT(len, throwE("four")))) == Left(4)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptt)  #99 (line in Coconut source)


def test_readert() -> None:  #107 (line in Coconut source)
    assert unIO(runReaderT((_coconut_op_U3e_U3e_U3e_U3d)(ask, (lambda env: local((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), asks((_coconut_complex_partial(_coconut.operator.add, {1: env}, 2, ())))))), 21)) == 63  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_readert)  #107 (line in Coconut source)


def test_writert() -> None:  #111 (line in Coconut source)
    prog = (_coconut_op_U3e_U3e_U3e_U3d)((_coconut_op_U3e_U3e_U3e)(tell(["a",]), tlift(Just(1))), (lambda x: (_coconut_op_U3e_U3e_U3e)(tell(["b",]), pure(x + 1))))  #112 (line in Coconut source)
    assert (asTypeOf)(runWriterT(prog), Just(None)) == Just((2, ["a", "b"]))  #113 (line in Coconut source)
    assert (asTypeOf)(runWriterT((_coconut_op_U3e_U3e_U3e)(tell(["a",]), tlift(nothing))), Just(None)) == nothing  #114 (line in Coconut source)
    assert (asTypeOf)(execWriterT(censor(lambda xs: xs * 2, tell([1,]))), Just(None)) == Just(  #115 (line in Coconut source)
        [1, 1])  #116 (line in Coconut source)
    assert (asTypeOf)(runWriterT(listen(tell("xy"))), Just(None)) == Just(  #118 (line in Coconut source)
        (((), "xy"), "xy"))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_writert)  #111 (line in Coconut source)


def test_transformer_stack() -> None:  #123 (line in Coconut source)
    log, record = _logger()  #124 (line in Coconut source)
    step = (_coconut_op_U3e_U3e_U3e_U3d)(get,  #125 (line in Coconut source)
        (lambda n: (_coconut_op_U3e_U3e_U3e)(liftIO(record(n)), (tlift(hoistMaybe(nothing)) if n > 1 else put(n + 1)))))  #126 (line in Coconut source)
    assert unIO(runMaybeT(runStateT((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(step, step), step), 0))) == nothing  #128 (line in Coconut source)
    assert log == [0, 1, 2]  #129 (line in Coconut source)
    assert unIO(runMaybeT(runStateT((_coconut_op_U3e_U3e_U3e)(step, step), 0))) == Just(((), 2))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformer_stack)  #123 (line in Coconut source)


def test_transformer_do_notation() -> None:  #133 (line in Coconut source)
    log, record = _logger()  #134 (line in Coconut source)

    @do  #136 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #137 (line in Coconut source)
    def prog() -> T.Any:  #137 (line in Coconut source)
        n = yield get  #138 (line in Coconut source)
        yield liftIO(record(n))  #139 (line in Coconut source)
        yield put(n + 10)  #140 (line in Coconut source)
        return n  #141 (line in Coconut source)


    assert unIO(runStateT(prog(), 1)) == (1, 11)  #143 (line in Coconut source)
    assert log == [1,]  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformer_do_notation)  #133 (line in Coconut source)


def test_rws() -> None:  #147 (line in Coconut source)
    import prelude.Control.Monad.RWS as R  #148 (line in Coconut source)
    from prelude.Control.Monad.Trans.RWS import runRWST  #149 (line in Coconut source)

    prog = (_coconut_op_U3e_U3e_U3e_U3d)(R.ask, (lambda r: (_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(R.tell([r,]), R.modify((_coconut_complex_partial(_coconut.operator.add, {1: r}, 2, ())))), R.gets((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))))  #151 (line in Coconut source)
    assert R.runRWS(prog, 3, 10) == (26, 13, [3,])  #152 (line in Coconut source)
    a, total, w = R.runRWS(  #153 (line in Coconut source)
        mapM_(lambda i: (_coconut_op_U3e_U3e_U3e)(R.tell([i,]), R.modify((_coconut_complex_partial(_coconut.operator.add, {1: i}, 2, ())))), range(10000)), None, 0)  #154 (line in Coconut source)
    assert (a, total, len(w)) == ((), 49995000, 10000)  #156 (line in Coconut source)
    assert (  #157 (line in Coconut source)
        R.runRWS((_coconut_op_U3e_U3e_U3e)(R.listen(R.tell("ab")), R.censor(str.upper, R.tell("cd"))), 0, 0)  #158 (line in Coconut source)
        == ((), 0, "abCD"))  #159 (line in Coconut source)
    assert R.evalRWS((_coconut_op_U3e_U3e_U3e_U3d)(R.state(lambda s: (s, s + 1)), (lambda x: R.tell([x,]))), 0, 1) == ((), [1,])  #161 (line in Coconut source)
    assert R.execRWS((_coconut_op_U3e_U3e_U3e)(R.put(9), R.tell("w")), 0, 1) == (9, "w")  #162 (line in Coconut source)
    log, record = _logger()  #163 (line in Coconut source)

    @do  #165 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #166 (line in Coconut source)
    def with_io() -> T.Any:  #166 (line in Coconut source)
        r = yield R.ask  #167 (line in Coconut source)
        yield R.tell("x")  #168 (line in Coconut source)
        s = yield R.get  #169 (line in Coconut source)
        yield R.put(s + r)  #170 (line in Coconut source)
        yield liftIO(record(s))  #171 (line in Coconut source)
        yield R.local((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), (_coconut_op_U3e_U3e_U3e_U3d)(R.asks(lambda x: x), (lambda rr: R.tell(str(rr)))))  #172 (line in Coconut source)
        return s  #173 (line in Coconut source)


    assert unIO(runRWST(with_io(), 2, 5)) == (5, 7, "x20")  #175 (line in Coconut source)
    assert log == [5,]  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rws)  #147 (line in Coconut source)


def test_ContT() -> None:  #179 (line in Coconut source)
    from prelude.Control.Monad.Cont import runCont  #180 (line in Coconut source)
    from prelude.Control.Monad.Cont import evalCont  #180 (line in Coconut source)
    from prelude.Control.Monad.Cont import evalContT  #180 (line in Coconut source)
    from prelude.Control.Monad.Cont import runContT  #180 (line in Coconut source)
    from prelude.Control.Monad.Cont import callCC  #180 (line in Coconut source)
    from prelude.Control.Monad.Cont import reset  #180 (line in Coconut source)
    from prelude.Control.Monad.Cont import shift  #180 (line in Coconut source)
    from prelude.Control.Monad.Cont import cont  #180 (line in Coconut source)
    from prelude.Control.Monad.Cont import mapCont  #180 (line in Coconut source)
    from prelude.Control.Monad.Cont import withCont  #180 (line in Coconut source)
    from prelude.base.foldable import forM_  #192 (line in Coconut source)

    # pure, fmap, and bind
    assert runCont((_coconut_op_U3e_U3e_U3e_U3d)(pure(3), (lambda x: pure(x * 2))), str) == "6"  #195 (line in Coconut source)
    assert evalCont(cont(lambda k: k(1) + k(2))) == 3  #196 (line in Coconut source)

    # callCC exits early
    @do  #199 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T})  #200 (line in Coconut source)
    def safe_div(x: int, y: int) -> T.Any:  #200 (line in Coconut source)
        result = yield callCC(lambda exit: (exit("div by zero") if y == 0 else pure(x // y)))  #201 (line in Coconut source)
        return result  #202 (line in Coconut source)


    assert evalCont(safe_div(10, 2)) == 5  #204 (line in Coconut source)
    assert evalCont(safe_div(1, 0)) == "div by zero"  #205 (line in Coconut source)

    @do  #207 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int})  #208 (line in Coconut source)
    def find_first(pred: T.Any, xs: T.List[int]) -> T.Any:  #208 (line in Coconut source)
        found = yield callCC(  #209 (line in Coconut source)
            lambda exit: (_coconut_op_U3e_U3e_U3e)(forM_(xs, lambda x: (exit(Just(x)) if pred(x) else pure(()))), pure(  #210 (line in Coconut source)
                nothing)))  #211 (line in Coconut source)
        return found  #214 (line in Coconut source)


    assert evalCont(find_first(lambda x: x > 2, [1, 2, 3, 4])) == Just(3)  #216 (line in Coconut source)
    assert evalCont(find_first(lambda x: x > 9, [1, 2, 3, 4])) == nothing  #217 (line in Coconut source)

    # delimited continuations: k is called twice
    assert evalCont(reset((_coconut_op_U3e_U3e_U3e_U3d)(shift(lambda k: pure(k(k(10)))), (lambda x: pure(x + 1))))) == 12  #220 (line in Coconut source)
    assert (  #221 (line in Coconut source)
        evalCont(fmap(lambda x: x * 2, reset(fmap((_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ())), shift(lambda k: pure(k(1) + k(2)))))))  #222 (line in Coconut source)
        == 46)  #223 (line in Coconut source)
    assert runCont(mapCont((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), pure(1)), ident) == 2  #225 (line in Coconut source)
    assert runCont(withCont(lambda k: (lambda x: k(x * 3)), pure(2)), ident) == 6  #226 (line in Coconut source)

    # long chains run in constant stack space
    assert evalCont((_coconut_op_U3e_U3e_U3e)(forM_(range(20000), lambda _: pure(())), pure("done"))) == "done"  #229 (line in Coconut source)

    # ContT over IO
    log, record = _logger()  #232 (line in Coconut source)
    io = evalContT(  #233 (line in Coconut source)
        callCC(lambda exit: (_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(liftIO(record(1)), exit("early")), liftIO(record(2)))))  #234 (line in Coconut source)
    assert unIO(io) == "early" and log == [1,]  #236 (line in Coconut source)
    assert (  #237 (line in Coconut source)
        unIO(runContT(forM_(range(3000), lambda x: liftIO(record(x))), lambda _: pure("ok")))  #238 (line in Coconut source)
        == "ok")  #239 (line in Coconut source)
    assert len(log) == 3001  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ContT)  #179 (line in Coconut source)


def test_MonadError() -> None:  #244 (line in Coconut source)
    from prelude.Control.Monad.Except import throwError  #245 (line in Coconut source)
    from prelude.Control.Monad.Except import catchError  #245 (line in Coconut source)
    from prelude.Control.Monad.Except import handleError  #245 (line in Coconut source)
    from prelude.Control.Monad.Except import liftEither  #245 (line in Coconut source)
    from prelude.Control.Monad.Except import tryError  #245 (line in Coconut source)
    from prelude.Control.Monad.Except import withError  #245 (line in Coconut source)
    from prelude.Control.Monad.Except import runExcept  #245 (line in Coconut source)
    from prelude.Control.Monad.Except import withExcept  #245 (line in Coconut source)
    from prelude.Control.Monad.Trans.State import StateT  #255 (line in Coconut source)

    # Either
    assert (asTypeOf)(throwError("bad"), Right(1)) == Left("bad")  #258 (line in Coconut source)
    assert catchError(Left("bad"), lambda e: Right(len(e))) == Right(3)  #259 (line in Coconut source)
    assert catchError(Right(1), lambda e: Right(0)) == Right(1)  #260 (line in Coconut source)
    assert ((_coconut_op_U3e_U3e_U3e_U3d)(Right(1), (lambda x: throwError("no") if x > 0 else pure(x)))) == Left("no")  #261 (line in Coconut source)
    assert (asTypeOf)(tryError(Left("e")), Right(0)) == Right(Left("e"))  #262 (line in Coconut source)
    assert tryError(Right(2)) == Right(Right(2))  #263 (line in Coconut source)
    assert (asTypeOf)(withError(str.upper, Left("e")), Right(0)) == Left("E")  #264 (line in Coconut source)
    assert handleError(lambda _: Right(9), Left(0)) == Right(9)  #265 (line in Coconut source)
    assert (asTypeOf)(liftEither(Left(1)), Right(0)) == Left(1)  #266 (line in Coconut source)

    # Maybe
    assert (asTypeOf)(throwError(()), Just(1)) == nothing  #269 (line in Coconut source)
    assert catchError(nothing, lambda _: Just(5)) == Just(5)  #270 (line in Coconut source)

    # IO
    io = catchError(  #273 (line in Coconut source)
        (asTypeOf)((asTypeOf)(throwError(ValueError("boom")), pure(1)), IO(lambda: 0)),  #274 (line in Coconut source)
        lambda e: pure(str(e)))  #275 (line in Coconut source)
    assert unIO(io) == "boom"  #277 (line in Coconut source)
    assert (  #278 (line in Coconut source)
        unIO(catchError(IO(lambda: 1 // 0), lambda e: pure(type(e).__name__)))  #279 (line in Coconut source)
        == "ZeroDivisionError")  #280 (line in Coconut source)
    assert (  #282 (line in Coconut source)
        unIO(catchError((asTypeOf)(throwError("msg"), IO(lambda: 0)), lambda e: pure(str(e))))  #283 (line in Coconut source)
        == "msg")  #284 (line in Coconut source)

    # ExceptT and Except
    @do  #288 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T})  #289 (line in Coconut source)
    def checked(x: int) -> T.Any:  #289 (line in Coconut source)
        y = yield (throwError("negative") if x < 0 else pure(x))  #290 (line in Coconut source)
        return y * 2  #291 (line in Coconut source)


    assert runExcept(checked(2)) == Right(4)  #293 (line in Coconut source)
    assert runExcept(checked(-1)) == Left("negative")  #294 (line in Coconut source)
    assert runExcept(catchError(checked(-1), lambda e: pure(len(e)))) == Right(8)  #295 (line in Coconut source)
    assert runExcept(withExcept(str.upper, checked(-1))) == Left("NEGATIVE")  #296 (line in Coconut source)

    # StateT over Either: throwError is lifted, and catchError restores the state
    @do  #299 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #300 (line in Coconut source)
    def stateful() -> T.Any:  #300 (line in Coconut source)
        yield put(10)  #301 (line in Coconut source)
        yield throwError("stop")  #302 (line in Coconut source)
        return "unreachable"  #303 (line in Coconut source)

    # (the inner monad is only known once the result is resolved)

    assert (asTypeOf)(runStateT(stateful(), 0), Right(0)) == Left("stop")  #306 (line in Coconut source)
    recovered = catchError(  #307 (line in Coconut source)
        (asTypeOf)(stateful(), StateT(lambda s: Right((0, s)))), lambda e: pure(e))  #308 (line in Coconut source)
    assert (asTypeOf)(runStateT(recovered, 0), Right(0)) == Right(("stop", 0))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_MonadError)  #244 (line in Coconut source)


def test_mtl_classes() -> None:  #313 (line in Coconut source)
    import prelude.Control.Monad.State.Class as SC  #314 (line in Coconut source)
    import prelude.Control.Monad.Reader.Class as RC  #315 (line in Coconut source)
    import prelude.Control.Monad.Writer.Class as WC  #316 (line in Coconut source)
    import prelude.Control.Monad.State as St  #317 (line in Coconut source)
    import prelude.Control.Monad.Reader as Rd  #318 (line in Coconut source)
    import prelude.Control.Monad.Writer as Wr  #319 (line in Coconut source)
    import prelude.Control.Monad.Except as E  #320 (line in Coconut source)
    import prelude.Control.Monad.Trans.RWS as RWST_  #321 (line in Coconut source)
    import prelude.Data.Functor.Identity as Id  #322 (line in Coconut source)

    @do  #324 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #325 (line in Coconut source)
    def counter() -> T.Any:  #325 (line in Coconut source)
        n = yield SC.get  #326 (line in Coconut source)
        yield SC.put(n + 1)  #327 (line in Coconut source)
        yield SC.modify((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())))  #328 (line in Coconut source)
        m = yield SC.gets(str)  #329 (line in Coconut source)
        return m  #330 (line in Coconut source)

    # the same code runs in State, StateT, and RWST

    assert St.runState(counter(), 1) == ("20", 20)  #333 (line in Coconut source)
    assert unIO((asTypeOf)(runStateT(counter(), 1), IO(lambda: None))) == ("20", 20)  #334 (line in Coconut source)
    assert (  #335 (line in Coconut source)
        ((asTypeOf)(RWST_.runRWST(counter(), None, 1), Id.Identity(None))).runIdentity[:2]  #336 (line in Coconut source)
        == ("20", 20))  #337 (line in Coconut source)

    # get and put are lifted through ExceptT
    @do  #341 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #342 (line in Coconut source)
    def guarded() -> T.Any:  #342 (line in Coconut source)
        n = yield SC.get  #343 (line in Coconut source)
        yield SC.put(n * 2)  #344 (line in Coconut source)
        if n > 5:  #345 (line in Coconut source)
            yield E.throwError("too big")  #346 (line in Coconut source)
        return n  #347 (line in Coconut source)


    assert St.runState(runExceptT(guarded()), 2) == (Right(2), 4)  #349 (line in Coconut source)
    assert St.runState(runExceptT(guarded()), 9) == (Left("too big"), 18)  #350 (line in Coconut source)
    assert St.runState(runExceptT(E.catchError(guarded(), lambda e: pure(len(e)))), 9) == (  #351 (line in Coconut source)
        Right(7), 18)  #352 (line in Coconut source)

    # ask and local through StateT
    @do  #356 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #357 (line in Coconut source)
    def env_and_state() -> T.Any:  #357 (line in Coconut source)
        r = yield RC.ask  #358 (line in Coconut source)
        n = yield SC.get  #359 (line in Coconut source)
        inner = yield RC.local((_coconut_complex_partial(_coconut.operator.add, {1: 100}, 2, ())), RC.asks(_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))  #360 (line in Coconut source)
        yield SC.put(n + r)  #361 (line in Coconut source)
        return inner  #362 (line in Coconut source)


    assert Rd.runReader(runStateT(env_and_state(), 1), 5) == (210, 6)  #364 (line in Coconut source)
    assert Rd.runReader(RC.local((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), RC.ask), 1) == 2  #365 (line in Coconut source)
    # plain functions are Reader monads
    assert ((asTypeOf)(RC.ask, (lambda x: x)))(3) == 3  # type: ignore  #367 (line in Coconut source)
    assert RC.local((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))(5) == 11  #368 (line in Coconut source)

    # tell, listen, and censor through StateT
    @do  #371 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #372 (line in Coconut source)
    def logged() -> T.Any:  #372 (line in Coconut source)
        n = yield SC.get  #373 (line in Coconut source)
        yield WC.tell([f"saw {n}",])  #374 (line in Coconut source)
        yield SC.put(n + 1)  #375 (line in Coconut source)
        return n  #376 (line in Coconut source)


    assert Wr.runWriter(runStateT(logged(), 1)) == ((1, 2), ["saw 1",])  #378 (line in Coconut source)
    assert Wr.runWriter(runStateT(WC.listen(logged()), 1)) == (  #379 (line in Coconut source)
        ((1, ["saw 1",]), 2), ["saw 1",])  #380 (line in Coconut source)
    assert (  #382 (line in Coconut source)
        Wr.runWriter(runStateT(WC.censor(lambda ws: [w.upper() for w in ws], logged()), 1))  #383 (line in Coconut source)
        == ((1, 2), ["SAW 1",]))  #384 (line in Coconut source)
    assert Wr.runWriter(WC.listens(len, WC.tell("abc"))) == (((), 3), "abc")  #386 (line in Coconut source)

    # all three in RWST
    @do  #389 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #390 (line in Coconut source)
    def rws_prog() -> T.Any:  #390 (line in Coconut source)
        r = yield RC.ask  #391 (line in Coconut source)
        yield WC.tell([r,])  #392 (line in Coconut source)
        yield SC.modify((_coconut_complex_partial(_coconut.operator.add, {1: r}, 2, ())))  #393 (line in Coconut source)
        s = yield SC.get  #394 (line in Coconut source)
        return s  #395 (line in Coconut source)


    assert (asTypeOf)(RWST_.runRWST(rws_prog(), 3, 10), Id.Identity(None)) == Id.Identity(  #397 (line in Coconut source)
        (13, 13, [3,]))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mtl_classes)  #313 (line in Coconut source)


def test_do_blocks_that_start_with_plain_actions() -> None:  #402 (line in Coconut source)
    """A block whose first action is of State, Reader, or Writer can still be in a transformer."""  #403 (line in Coconut source)
    log, say = _logger()  #404 (line in Coconut source)

    @do  #406 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #407 (line in Coconut source)
    async def counting() -> T.Any:  #407 (line in Coconut source)
        n = await State.get  #408 (line in Coconut source)
        await State.put(n + 1)  #409 (line in Coconut source)
        await liftIO(say(n))  #410 (line in Coconut source)
        await State.modify((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())))  #411 (line in Coconut source)
        return pure(n)  #412 (line in Coconut source)


    @do  #414 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #415 (line in Coconut source)
    async def asking() -> T.Any:  #415 (line in Coconut source)
        r = await Reader.ask  #416 (line in Coconut source)
        r2 = await Reader.asks((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #417 (line in Coconut source)
        await tlift(say((r, r2)))  #418 (line in Coconut source)
        return Reader.asks((_coconut_complex_partial(_coconut.operator.mul, {1: r}, 2, ())))  #419 (line in Coconut source)


    @do  #421 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #422 (line in Coconut source)
    async def telling() -> T.Any:  #422 (line in Coconut source)
        await Writer.tell(["a",])  #423 (line in Coconut source)
        await tlift(say("told"))  #424 (line in Coconut source)
        await Writer.tell(["b",])  #425 (line in Coconut source)
        return pure(1)  #426 (line in Coconut source)


    assert (  #428 (line in Coconut source)
        unIO(runStateT(counting(), 1)) == (1, 20) and unIO(runReaderT(asking(), 3)) == 9)  #429 (line in Coconut source)
    assert unIO(runWriterT(telling())) == (1, ["a", "b"]) and log == [1, (3, 4), "told"]  #431 (line in Coconut source)

    @do  #433 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T})  #434 (line in Coconut source)
    async def failing(n: int) -> T.Any:  #434 (line in Coconut source)
        s = await State.get  #435 (line in Coconut source)
        await State.put(s + n)  #436 (line in Coconut source)
        if s > 2:  #437 (line in Coconut source)
            return throwError("too big")  #438 (line in Coconut source)
        return failing(n)  #439 (line in Coconut source)

    # with the transformers either way around

    assert State.runState(runExceptT(failing(1)), 0) == (Left("too big"), 4)  #442 (line in Coconut source)
    assert unIO(runExceptT(runStateT(failing(1), 0))) == Left("too big")  #443 (line in Coconut source)

    # a long run of them is still one action
    @do  #446 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #447 (line in Coconut source)
    async def long() -> T.Any:  #447 (line in Coconut source)
        await mapM_(lambda x: State.modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))), range(5000))  #448 (line in Coconut source)
        await tlift(say("end"))  #449 (line in Coconut source)
        return State.get  #450 (line in Coconut source)


    assert unIO(runStateT(long(), 0))[0] == sum(range(5000))  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do_blocks_that_start_with_plain_actions)  #402 (line in Coconut source)


def test_alternative_through_transformers():  #455 (line in Coconut source)
    # a transformer without an instance of its own uses the inner monad's
    failed: T.Any = (_coconut_op_U3e_U3e_U3e)(tell(["lost",]), tlift(nothing))  #457 (line in Coconut source)
    assert runWriterT((_coconut_op_U3c_U7c_U3e)(failed, tell(["kept",]))) == Just(((), ["kept",]))  #458 (line in Coconut source)
    assert runWriterT((_coconut_op_U3c_U7c_U3e)(tlift(Just(1)), tlift(Just(2)))) == Just((1, mempty))  #459 (line in Coconut source)
    assert runWriterT((_coconut_op_U3c_U7c_U3e)(tlift(Just(1)), failed)) == Just((1, mempty))  #460 (line in Coconut source)
    assert runWriterT((_coconut_op_U3c_U7c_U3e)(failed, empty)) == nothing  #461 (line in Coconut source)
    assert evalRWST((_coconut_op_U3c_U7c_U3e)(tlift(nothing), rws(lambda _r, _s: (5, 0, "x"))), 0, 0) == Just(  #462 (line in Coconut source)
        (5, "x"))  #463 (line in Coconut source)
    assert (  #465 (line in Coconut source)
        (asTypeOf)(evalRWST((_coconut_op_U3c_U7c_U3e)(empty, rws(lambda r, s: (r + s, 0, "x"))), 1, 2), Just(1))  #466 (line in Coconut source)
        == Just((3, "x")))  #467 (line in Coconut source)



def test_empty_errors():  #471 (line in Coconut source)
    assert (asTypeOf)(runExceptT(asTypeOf(empty, throwE("x"))), Just(1)) == Just(  #472 (line in Coconut source)
        Left(mempty))  #473 (line in Coconut source)
    assert (asTypeOf)(runExceptT((_coconut_op_U3c_U7c_U3e)(empty, throwE("x"))), Just(1)) == Just(Left("x"))  #475 (line in Coconut source)
    caught = runCatchT((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(CatchPure.throwM(ValueError("x")), pure(5)), pure(6)))  #476 (line in Coconut source)
    assert (asTypeOf)(caught, Just(1)) == Just(Right(5))  #477 (line in Coconut source)



def test_any_number_of_writers():  #480 (line in Coconut source)
    @_coconut_tco  #481 (line in Coconut source)
    def noted(n: int):  #481 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(modify((_coconut_complex_partial(_coconut.operator.add, {1: n}, 2, ()))), tlift(Writer.tell([n,])))  #481 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(noted, None, lambda: {"int": lambda: int})  #481 (line in Coconut source)


    expected = list(range(5000))  #482 (line in Coconut source)
    assert Writer.runWriter(runStateT(mapM_(noted, expected), 0)) == (  #483 (line in Coconut source)
        ((), sum(expected)),  #484 (line in Coconut source)
        expected)  #485 (line in Coconut source)

    @do  #488 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "Writer": lambda: not TYPE_CHECKING and Writer, "T": lambda: not TYPE_CHECKING and T})  #489 (line in Coconut source)
    async def count_to(n: int, last: int) -> Writer.Writer[T.List[int], int]:  #489 (line in Coconut source)
        await Writer.tell([n,])  #490 (line in Coconut source)
        return pure(n) if n == last else count_to(n + 1, last)  #491 (line in Coconut source)


    counting = count_to(0, 4999)  #493 (line in Coconut source)
    assert Writer.runWriter(counting) == (4999, expected) == counting.runWriter  #494 (line in Coconut source)
    # one that's bound to another can be looked at before the whole is run
    inner = Writer.tell("a").__bind__(lambda _: (  #496 (line in Coconut source)
        pure(((seqM)(Writer.tell("b"), Writer.writer((5, "c")))).runWriter)))  #497 (line in Coconut source)
    assert Writer.runWriter(inner) == ((5, "bc"), "a")  #499 (line in Coconut source)
    assert Writer.runWriter((seqM)(Writer.tell("a"), Writer.listen((seqM)(Writer.tell("b"), Writer.tell("c"))))) == (  #500 (line in Coconut source)
        ((), "bc"), "abc")  #501 (line in Coconut source)
