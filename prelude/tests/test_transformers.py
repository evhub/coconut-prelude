#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa092a070

# Compiled with Coconut version 3.4.0-post_dev14
# This file was compiled from ../../prelude-source/tests/test_transformers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the monad transformers (Control.Monad.Trans.*)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev14', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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

from prelude.base.types import Just  #5 (line in Coconut source)
from prelude.base.types import nothing  #5 (line in Coconut source)
from prelude.base.types import Right  #5 (line in Coconut source)
from prelude.base.types import Left  #5 (line in Coconut source)
from prelude.base.classes import fmap  #6 (line in Coconut source)
from prelude.base.classes import fmapConstFlipped  #6 (line in Coconut source)
from prelude.base.classes import pure  #6 (line in Coconut source)
from prelude.base.classes import asTypeOf  #6 (line in Coconut source)
from prelude.base.foldable import mapM_  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.Control.Monad import Reader  #10 (line in Coconut source)
from prelude.Control.Monad import State  #11 (line in Coconut source)
from prelude.Control.Monad import Writer  #12 (line in Coconut source)
from prelude.Control.Monad.Trans import lift as tlift  #13 (line in Coconut source)
from prelude.Control.Monad.Trans import liftIO  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.State import execStateT  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.State import get  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.State import put  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.State import modify  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.State import gets  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import hoistMaybe  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import maybeToExceptT  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import throwE  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import catchE  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import tryE  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import withExceptT  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ask  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import asks  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import local  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import execWriterT  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import tell  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import listen  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import censor  #18 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #19 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #20 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #20 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #20 (line in Coconut source)


def _logger() -> (_coconut.typing.Tuple[T.List[T.Any], _coconut.typing.Callable[[T.Any], IO]]):  #23 (line in Coconut source)
    log: T.List[T.Any] = []  #24 (line in Coconut source)
    return log, (lambda x: IO(lambda: log.append(x) or ()))  # NOQA (test logging)  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logger)  #23 (line in Coconut source)


def test_statet_io() -> None:  #28 (line in Coconut source)
    log, record = _logger()  #29 (line in Coconut source)
    counter = (_coconut_op_U3e_U3e_U3e_U3d)(get, (lambda n: (_coconut_op_U3e_U3e_U3e)(tlift(record(n)), put(n + 1))))  #30 (line in Coconut source)
    assert unIO(runStateT((_coconut_op_U3e_U3e_U3e)(counter, counter), 0)) == ((), 2)  #31 (line in Coconut source)
    assert log == [0, 1]  #32 (line in Coconut source)
    assert unIO(evalStateT(gets((_coconut_complex_partial(_coconut.operator.mul, {1: 3}, 2, ()))), 2)) == 6  #33 (line in Coconut source)
    assert unIO(execStateT(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), 2)) == 3  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_statet_io)  #28 (line in Coconut source)


def test_statet_stack_safe() -> None:  #37 (line in Coconut source)
    assert unIO(runStateT(mapM_(lambda _: modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), range(10000)), 0)) == ((), 10000)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_statet_stack_safe)  #37 (line in Coconut source)


def test_statet_other_monads() -> None:  #41 (line in Coconut source)
    assert (asTypeOf)(runStateT((_coconut_op_U3e_U3e_U3e_U3d)(get, (lambda n: put(n * 2))), 5), Just(None)) == Just(((), 10))  #42 (line in Coconut source)
    nondet = (_coconut_op_U3e_U3e_U3e_U3d)(tlift([1, 2]), (lambda x: (_coconut_op_U3e_U3e_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))), pure(x))))  #43 (line in Coconut source)
    assert (asTypeOf)(runStateT(nondet, 10), []) == [(1, 11), (2, 12)]  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_statet_other_monads)  #41 (line in Coconut source)


def test_plain_actions_in_transformers() -> None:  #47 (line in Coconut source)
# as in mtl, the modify and tell of State and Writer work in anything over StateT and WriterT
    assert runStateT((_coconut_op_U3e_U3e_U3e_U3d)(tlift(Just(3)), (lambda x: (fmapConstFlipped)(State.modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))), x))), 1) == Just((3, 4))  #49 (line in Coconut source)
    assert (asTypeOf)(runStateT(runExceptT((_coconut_op_U3e_U3e_U3e)(State.modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), State.get)), 1), Just(None)) == Just((Right(2), 2))  #50 (line in Coconut source)
    assert runWriterT((_coconut_op_U3e_U3e_U3e_U3d)(tlift(Just(3)), (lambda x: Writer.tell([x,])))) == Just(((), [3,]))  #51 (line in Coconut source)
    assert runReaderT((_coconut_op_U3e_U3e_U3e_U3d)(tlift(Just(3)), (lambda x: Reader.asks((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))))), 1) == Just(4)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_plain_actions_in_transformers)  #47 (line in Coconut source)


def test_maybet() -> None:  #55 (line in Coconut source)
    log, record = _logger()  #56 (line in Coconut source)
    safe = (lambda x: hoistMaybe(Just(x) if x > 0 else nothing))  #57 (line in Coconut source)
    assert unIO(runMaybeT((_coconut_op_U3e_U3e_U3e_U3d)(safe(1), (lambda x: (_coconut_op_U3e_U3e_U3e)(liftIO(record(x)), safe(x - 1)))))) == nothing  #58 (line in Coconut source)
    assert log == [1,]  #59 (line in Coconut source)
    assert unIO(runMaybeT((_coconut_op_U3c_U7c_U3e)(safe(0), safe(5)))) == Just(5)  #60 (line in Coconut source)
    assert unIO(runExceptT(maybeToExceptT("none", safe(0)))) == Left("none")  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_maybet)  #55 (line in Coconut source)


def test_exceptt() -> None:  #64 (line in Coconut source)
    handled = (catchE)(throwE("bad"), (lambda e: pure(len(e))))  #65 (line in Coconut source)
    assert unIO(runExceptT(handled)) == Right(3)  #66 (line in Coconut source)
    assert unIO(runExceptT((_coconut_op_U3e_U3e_U3e_U3d)(pure(1), (lambda x: (_coconut_op_U3e_U3e_U3e)(throwE("err"), pure(x)))))) == Left("err")  #67 (line in Coconut source)
    assert unIO(runExceptT(tryE(throwE("e")))) == Right(Left("e"))  #68 (line in Coconut source)
    assert unIO(runExceptT(withExceptT(len, throwE("four")))) == Left(4)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptt)  #64 (line in Coconut source)


def test_readert() -> None:  #72 (line in Coconut source)
    assert unIO(runReaderT((_coconut_op_U3e_U3e_U3e_U3d)(ask, (lambda env: local((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), asks((_coconut_complex_partial(_coconut.operator.add, {1: env}, 2, ())))))), 21)) == 63  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_readert)  #72 (line in Coconut source)


def test_writert() -> None:  #76 (line in Coconut source)
    prog = (_coconut_op_U3e_U3e_U3e_U3d)((_coconut_op_U3e_U3e_U3e)(tell(["a",]), tlift(Just(1))), (lambda x: (_coconut_op_U3e_U3e_U3e)(tell(["b",]), pure(x + 1))))  #77 (line in Coconut source)
    assert (asTypeOf)(runWriterT(prog), Just(None)) == Just((2, ["a", "b"]))  #78 (line in Coconut source)
    assert (asTypeOf)(runWriterT((_coconut_op_U3e_U3e_U3e)(tell(["a",]), tlift(nothing))), Just(None)) == nothing  #79 (line in Coconut source)
    assert (asTypeOf)(execWriterT(censor(lambda xs: xs * 2, tell([1,]))), Just(None)) == Just([1, 1])  #80 (line in Coconut source)
    assert (asTypeOf)(runWriterT(listen(tell("xy"))), Just(None)) == Just((((), "xy"), "xy"))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_writert)  #76 (line in Coconut source)


def test_transformer_stack() -> None:  #84 (line in Coconut source)
    log, record = _logger()  #85 (line in Coconut source)
    step = (_coconut_op_U3e_U3e_U3e_U3d)(get, (lambda n: (_coconut_op_U3e_U3e_U3e)(liftIO(record(n)), (tlift(hoistMaybe(nothing)) if n > 1 else put(n + 1)))))  #86 (line in Coconut source)
    assert unIO(runMaybeT(runStateT((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(step, step), step), 0))) == nothing  #87 (line in Coconut source)
    assert log == [0, 1, 2]  #88 (line in Coconut source)
    assert unIO(runMaybeT(runStateT((_coconut_op_U3e_U3e_U3e)(step, step), 0))) == Just(((), 2))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformer_stack)  #84 (line in Coconut source)


def test_transformer_do_notation() -> None:  #92 (line in Coconut source)
    log, record = _logger()  #93 (line in Coconut source)

    @do  #95 (line in Coconut source)
    def prog() -> T.Any:  #96 (line in Coconut source)
        n = yield get  #97 (line in Coconut source)
        yield liftIO(record(n))  #98 (line in Coconut source)
        yield put(n + 10)  #99 (line in Coconut source)
        return n  #100 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prog, None, {"T": lambda: T})  #95 (line in Coconut source)


    assert unIO(runStateT(prog(), 1)) == (1, 11)  #102 (line in Coconut source)
    assert log == [1,]  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformer_do_notation)  #92 (line in Coconut source)


def test_rws() -> None:  #106 (line in Coconut source)
    import prelude.Control.Monad.RWS as R  #107 (line in Coconut source)
    from prelude.Control.Monad.Trans.RWS import runRWST  #108 (line in Coconut source)

    prog = (_coconut_op_U3e_U3e_U3e_U3d)(R.ask, (lambda r: (_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(R.tell([r,]), R.modify((_coconut_complex_partial(_coconut.operator.add, {1: r}, 2, ())))), R.gets((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))))  #110 (line in Coconut source)
    assert R.runRWS(prog, 3, 10) == (26, 13, [3,])  #111 (line in Coconut source)
    a, total, w = R.runRWS(mapM_(lambda i: (_coconut_op_U3e_U3e_U3e)(R.tell([i,]), R.modify((_coconut_complex_partial(_coconut.operator.add, {1: i}, 2, ())))), range(10000)), None, 0)  #112 (line in Coconut source)
    assert (a, total, len(w)) == ((), 49995000, 10000)  #113 (line in Coconut source)
    assert R.runRWS((_coconut_op_U3e_U3e_U3e)(R.listen(R.tell("ab")), R.censor(str.upper, R.tell("cd"))), 0, 0) == ((), 0, "abCD")  #114 (line in Coconut source)
    assert R.evalRWS((_coconut_op_U3e_U3e_U3e_U3d)(R.state(lambda s: (s, s + 1)), (lambda x: R.tell([x,]))), 0, 1) == ((), [1,])  #115 (line in Coconut source)
    assert R.execRWS((_coconut_op_U3e_U3e_U3e)(R.put(9), R.tell("w")), 0, 1) == (9, "w")  #116 (line in Coconut source)
    log, record = _logger()  #117 (line in Coconut source)

    @do  #119 (line in Coconut source)
    def with_io() -> T.Any:  #120 (line in Coconut source)
        r = yield R.ask  #121 (line in Coconut source)
        yield R.tell("x")  #122 (line in Coconut source)
        s = yield R.get  #123 (line in Coconut source)
        yield R.put(s + r)  #124 (line in Coconut source)
        yield liftIO(record(s))  #125 (line in Coconut source)
        yield R.local((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), (_coconut_op_U3e_U3e_U3e_U3d)(R.asks(lambda x: x), (lambda rr: R.tell(str(rr)))))  #126 (line in Coconut source)
        return s  #127 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_io, None, {"T": lambda: T})  #119 (line in Coconut source)


    assert unIO(runRWST(with_io(), 2, 5)) == (5, 7, "x20")  #129 (line in Coconut source)
    assert log == [5,]  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rws)  #106 (line in Coconut source)


def test_ContT() -> None:  #133 (line in Coconut source)
    from prelude.Control.Monad.Cont import runCont  #134 (line in Coconut source)
    from prelude.Control.Monad.Cont import evalCont  #134 (line in Coconut source)
    from prelude.Control.Monad.Cont import evalContT  #134 (line in Coconut source)
    from prelude.Control.Monad.Cont import runContT  #134 (line in Coconut source)
    from prelude.Control.Monad.Cont import callCC  #134 (line in Coconut source)
    from prelude.Control.Monad.Cont import reset  #134 (line in Coconut source)
    from prelude.Control.Monad.Cont import shift  #134 (line in Coconut source)
    from prelude.Control.Monad.Cont import cont  #134 (line in Coconut source)
    from prelude.Control.Monad.Cont import mapCont  #134 (line in Coconut source)
    from prelude.Control.Monad.Cont import withCont  #134 (line in Coconut source)
    from prelude.base.foldable import forM_  #146 (line in Coconut source)

# pure, fmap, and bind
    assert runCont((_coconut_op_U3e_U3e_U3e_U3d)(pure(3), (lambda x: pure(x * 2))), str) == "6"  #149 (line in Coconut source)
    assert evalCont(cont(lambda k: k(1) + k(2))) == 3  #150 (line in Coconut source)

# callCC exits early
    @do  #153 (line in Coconut source)
    def safe_div(x: int, y: int) -> T.Any:  #154 (line in Coconut source)
        result = yield callCC(lambda exit: (exit("div by zero") if y == 0 else pure(x // y)))  #155 (line in Coconut source)
        return result  #156 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(safe_div, None, {"int": lambda: int, "T": lambda: T})  #153 (line in Coconut source)


    assert evalCont(safe_div(10, 2)) == 5  #158 (line in Coconut source)
    assert evalCont(safe_div(1, 0)) == "div by zero"  #159 (line in Coconut source)

    @do  #161 (line in Coconut source)
    def find_first(pred: T.Any, xs: T.List[int]) -> T.Any:  #162 (line in Coconut source)
        found = yield callCC(lambda exit: (_coconut_op_U3e_U3e_U3e)(forM_(xs, lambda x: (exit(Just(x)) if pred(x) else pure(()))), pure(nothing)))  #163 (line in Coconut source)
        return found  #164 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(find_first, None, {"T": lambda: T, "int": lambda: int})  #161 (line in Coconut source)


    assert evalCont(find_first(lambda x: x > 2, [1, 2, 3, 4])) == Just(3)  #166 (line in Coconut source)
    assert evalCont(find_first(lambda x: x > 9, [1, 2, 3, 4])) == nothing  #167 (line in Coconut source)

# delimited continuations: k is called twice
    assert evalCont(reset((_coconut_op_U3e_U3e_U3e_U3d)(shift(lambda k: pure(k(k(10)))), (lambda x: pure(x + 1))))) == 12  #170 (line in Coconut source)
    assert evalCont(fmap(lambda x: x * 2, reset(fmap((_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ())), shift(lambda k: pure(k(1) + k(2))))))) == 46  #171 (line in Coconut source)
    assert runCont(mapCont((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), pure(1)), ident) == 2  #172 (line in Coconut source)
    assert runCont(withCont(lambda k: (lambda x: k(x * 3)), pure(2)), ident) == 6  #173 (line in Coconut source)

# long chains run in constant stack space
    assert evalCont((_coconut_op_U3e_U3e_U3e)(forM_(range(20000), lambda _: pure(())), pure("done"))) == "done"  #176 (line in Coconut source)

# ContT over IO
    log, record = _logger()  #179 (line in Coconut source)
    io = evalContT(callCC(lambda exit: (_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(liftIO(record(1)), exit("early")), liftIO(record(2)))))  #180 (line in Coconut source)
    assert unIO(io) == "early" and log == [1,]  #181 (line in Coconut source)
    assert unIO(runContT(forM_(range(3000), lambda x: liftIO(record(x))), lambda _: pure("ok"))) == "ok"  #182 (line in Coconut source)
    assert len(log) == 3001  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ContT)  #133 (line in Coconut source)


def test_MonadError() -> None:  #186 (line in Coconut source)
    from prelude.Control.Monad.Except import throwError  #187 (line in Coconut source)
    from prelude.Control.Monad.Except import catchError  #187 (line in Coconut source)
    from prelude.Control.Monad.Except import handleError  #187 (line in Coconut source)
    from prelude.Control.Monad.Except import liftEither  #187 (line in Coconut source)
    from prelude.Control.Monad.Except import tryError  #187 (line in Coconut source)
    from prelude.Control.Monad.Except import withError  #187 (line in Coconut source)
    from prelude.Control.Monad.Except import runExcept  #187 (line in Coconut source)
    from prelude.Control.Monad.Except import withExcept  #187 (line in Coconut source)
    from prelude.Control.Monad.Trans.State import StateT  #197 (line in Coconut source)

# Either
    assert (asTypeOf)(throwError("bad"), Right(1)) == Left("bad")  #200 (line in Coconut source)
    assert catchError(Left("bad"), lambda e: Right(len(e))) == Right(3)  #201 (line in Coconut source)
    assert catchError(Right(1), lambda e: Right(0)) == Right(1)  #202 (line in Coconut source)
    assert ((_coconut_op_U3e_U3e_U3e_U3d)(Right(1), (lambda x: throwError("no") if x > 0 else pure(x)))) == Left("no")  #203 (line in Coconut source)
    assert (asTypeOf)(tryError(Left("e")), Right(0)) == Right(Left("e"))  #204 (line in Coconut source)
    assert tryError(Right(2)) == Right(Right(2))  #205 (line in Coconut source)
    assert (asTypeOf)(withError(str.upper, Left("e")), Right(0)) == Left("E")  #206 (line in Coconut source)
    assert handleError(lambda _: Right(9), Left(0)) == Right(9)  #207 (line in Coconut source)
    assert (asTypeOf)(liftEither(Left(1)), Right(0)) == Left(1)  #208 (line in Coconut source)

# Maybe
    assert (asTypeOf)(throwError(()), Just(1)) == nothing  #211 (line in Coconut source)
    assert catchError(nothing, lambda _: Just(5)) == Just(5)  #212 (line in Coconut source)

# IO
    io = catchError((asTypeOf)((asTypeOf)(throwError(ValueError("boom")), pure(1)), IO(lambda: 0)), lambda e: pure(str(e)))  #215 (line in Coconut source)
    assert unIO(io) == "boom"  #216 (line in Coconut source)
    assert unIO(catchError(IO(lambda: 1 // 0), lambda e: pure(type(e).__name__))) == "ZeroDivisionError"  #217 (line in Coconut source)
    assert unIO(catchError((asTypeOf)(throwError("msg"), IO(lambda: 0)), lambda e: pure(str(e)))) == "msg"  #218 (line in Coconut source)

# ExceptT and Except
    @do  #221 (line in Coconut source)
    def checked(x: int) -> T.Any:  #222 (line in Coconut source)
        y = yield (throwError("negative") if x < 0 else pure(x))  #223 (line in Coconut source)
        return y * 2  #224 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(checked, None, {"int": lambda: int, "T": lambda: T})  #221 (line in Coconut source)


    assert runExcept(checked(2)) == Right(4)  #226 (line in Coconut source)
    assert runExcept(checked(-1)) == Left("negative")  #227 (line in Coconut source)
    assert runExcept(catchError(checked(-1), lambda e: pure(len(e)))) == Right(8)  #228 (line in Coconut source)
    assert runExcept(withExcept(str.upper, checked(-1))) == Left("NEGATIVE")  #229 (line in Coconut source)

# StateT over Either: throwError is lifted, and catchError restores the state
    @do  #232 (line in Coconut source)
    def stateful() -> T.Any:  #233 (line in Coconut source)
        yield put(10)  #234 (line in Coconut source)
        yield throwError("stop")  #235 (line in Coconut source)
        return "unreachable"  #236 (line in Coconut source)

# (the inner monad is only known once the result is resolved)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateful, None, {"T": lambda: T})  #232 (line in Coconut source)


    assert (asTypeOf)(runStateT(stateful(), 0), Right(0)) == Left("stop")  #239 (line in Coconut source)
    recovered = catchError((asTypeOf)(stateful(), StateT(lambda s: Right((0, s)))), lambda e: pure(e))  #240 (line in Coconut source)
    assert (asTypeOf)(runStateT(recovered, 0), Right(0)) == Right(("stop", 0))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_MonadError)  #186 (line in Coconut source)


def test_mtl_classes() -> None:  #244 (line in Coconut source)
    import prelude.Control.Monad.State.Class as SC  #245 (line in Coconut source)
    import prelude.Control.Monad.Reader.Class as RC  #246 (line in Coconut source)
    import prelude.Control.Monad.Writer.Class as WC  #247 (line in Coconut source)
    import prelude.Control.Monad.State as St  #248 (line in Coconut source)
    import prelude.Control.Monad.Reader as Rd  #249 (line in Coconut source)
    import prelude.Control.Monad.Writer as Wr  #250 (line in Coconut source)
    import prelude.Control.Monad.Except as E  #251 (line in Coconut source)
    import prelude.Control.Monad.Trans.RWS as RWST_  #252 (line in Coconut source)
    import prelude.Data.Functor.Identity as Id  #253 (line in Coconut source)

    @do  #255 (line in Coconut source)
    def counter() -> T.Any:  #256 (line in Coconut source)
        n = yield SC.get  #257 (line in Coconut source)
        yield SC.put(n + 1)  #258 (line in Coconut source)
        yield SC.modify((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())))  #259 (line in Coconut source)
        m = yield SC.gets(str)  #260 (line in Coconut source)
        return m  #261 (line in Coconut source)

# the same code runs in State, StateT, and RWST

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(counter, None, {"T": lambda: T})  #255 (line in Coconut source)


    assert St.runState(counter(), 1) == ("20", 20)  #264 (line in Coconut source)
    assert unIO((asTypeOf)(runStateT(counter(), 1), IO(lambda: None))) == ("20", 20)  #265 (line in Coconut source)
    assert ((asTypeOf)(RWST_.runRWST(counter(), None, 1), Id.Identity(None))).runIdentity[:2] == ("20", 20)  #266 (line in Coconut source)

# get and put are lifted through ExceptT
    @do  #269 (line in Coconut source)
    def guarded() -> T.Any:  #270 (line in Coconut source)
        n = yield SC.get  #271 (line in Coconut source)
        yield SC.put(n * 2)  #272 (line in Coconut source)
        if n > 5:  #273 (line in Coconut source)
            yield E.throwError("too big")  #274 (line in Coconut source)
        return n  #275 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(guarded, None, {"T": lambda: T})  #269 (line in Coconut source)


    assert St.runState(runExceptT(guarded()), 2) == (Right(2), 4)  #277 (line in Coconut source)
    assert St.runState(runExceptT(guarded()), 9) == (Left("too big"), 18)  #278 (line in Coconut source)
    assert St.runState(runExceptT(E.catchError(guarded(), lambda e: pure(len(e)))), 9) == (Right(7), 18)  #279 (line in Coconut source)

# ask and local through StateT
    @do  #282 (line in Coconut source)
    def env_and_state() -> T.Any:  #283 (line in Coconut source)
        r = yield RC.ask  #284 (line in Coconut source)
        n = yield SC.get  #285 (line in Coconut source)
        inner = yield RC.local((_coconut_complex_partial(_coconut.operator.add, {1: 100}, 2, ())), RC.asks(_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))  #286 (line in Coconut source)
        yield SC.put(n + r)  #287 (line in Coconut source)
        return inner  #288 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(env_and_state, None, {"T": lambda: T})  #282 (line in Coconut source)


    assert Rd.runReader(runStateT(env_and_state(), 1), 5) == (210, 6)  #290 (line in Coconut source)
    assert Rd.runReader(RC.local((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), RC.ask), 1) == 2  #291 (line in Coconut source)
# plain functions are Reader monads
    assert ((asTypeOf)(RC.ask, (lambda x: x)))(3) == 3  # type: ignore  #293 (line in Coconut source)
    assert RC.local((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))(5) == 11  #294 (line in Coconut source)

# tell, listen, and censor through StateT
    @do  #297 (line in Coconut source)
    def logged() -> T.Any:  #298 (line in Coconut source)
        n = yield SC.get  #299 (line in Coconut source)
        yield WC.tell(["saw {_coconut_format_0}".format(_coconut_format_0=(n)),])  #300 (line in Coconut source)
        yield SC.put(n + 1)  #301 (line in Coconut source)
        return n  #302 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(logged, None, {"T": lambda: T})  #297 (line in Coconut source)


    assert Wr.runWriter(runStateT(logged(), 1)) == ((1, 2), ["saw 1",])  #304 (line in Coconut source)
    assert Wr.runWriter(runStateT(WC.listen(logged()), 1)) == (((1, ["saw 1",]), 2), ["saw 1",])  #305 (line in Coconut source)
    assert Wr.runWriter(runStateT(WC.censor(lambda ws: [w.upper() for w in ws], logged()), 1)) == ((1, 2), ["SAW 1",])  #306 (line in Coconut source)
    assert Wr.runWriter(WC.listens(len, WC.tell("abc"))) == (((), 3), "abc")  #307 (line in Coconut source)

# all three in RWST
    @do  #310 (line in Coconut source)
    def rws_prog() -> T.Any:  #311 (line in Coconut source)
        r = yield RC.ask  #312 (line in Coconut source)
        yield WC.tell([r,])  #313 (line in Coconut source)
        yield SC.modify((_coconut_complex_partial(_coconut.operator.add, {1: r}, 2, ())))  #314 (line in Coconut source)
        s = yield SC.get  #315 (line in Coconut source)
        return s  #316 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rws_prog, None, {"T": lambda: T})  #310 (line in Coconut source)


    assert (asTypeOf)(RWST_.runRWST(rws_prog(), 3, 10), Id.Identity(None)) == Id.Identity((13, 13, [3,]))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mtl_classes)  #244 (line in Coconut source)


def test_do_blocks_that_start_with_plain_actions() -> None:  #321 (line in Coconut source)
    """A block whose first action is of State, Reader, or Writer can still be in a transformer."""  #322 (line in Coconut source)
    log, say = _logger()  #323 (line in Coconut source)

    @do  #325 (line in Coconut source)
    async def counting() -> T.Any:  #326 (line in Coconut source)
        n = await State.get  #327 (line in Coconut source)
        await State.put(n + 1)  #328 (line in Coconut source)
        await liftIO(say(n))  #329 (line in Coconut source)
        await State.modify((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())))  #330 (line in Coconut source)
        return pure(n)  #331 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(counting, None, {"T": lambda: T})  #325 (line in Coconut source)


    @do  #333 (line in Coconut source)
    async def asking() -> T.Any:  #334 (line in Coconut source)
        r = await Reader.ask  #335 (line in Coconut source)
        r2 = await Reader.asks((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #336 (line in Coconut source)
        await tlift(say((r, r2)))  #337 (line in Coconut source)
        return Reader.asks((_coconut_complex_partial(_coconut.operator.mul, {1: r}, 2, ())))  #338 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(asking, None, {"T": lambda: T})  #333 (line in Coconut source)


    @do  #340 (line in Coconut source)
    async def telling() -> T.Any:  #341 (line in Coconut source)
        await Writer.tell(["a",])  #342 (line in Coconut source)
        await tlift(say("told"))  #343 (line in Coconut source)
        await Writer.tell(["b",])  #344 (line in Coconut source)
        return pure(1)  #345 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(telling, None, {"T": lambda: T})  #340 (line in Coconut source)


    assert unIO(runStateT(counting(), 1)) == (1, 20) and unIO(runReaderT(asking(), 3)) == 9  #347 (line in Coconut source)
    assert unIO(runWriterT(telling())) == (1, ["a", "b"]) and log == [1, (3, 4), "told"]  #348 (line in Coconut source)

    @do  #350 (line in Coconut source)
    async def failing(n: int) -> T.Any:  #351 (line in Coconut source)
        s = await State.get  #352 (line in Coconut source)
        await State.put(s + n)  #353 (line in Coconut source)
        if s > 2:  #354 (line in Coconut source)
            return throwError("too big")  #355 (line in Coconut source)
        return failing(n)  #356 (line in Coconut source)

# with the transformers either way around

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(failing, None, {"int": lambda: int, "T": lambda: T})  #350 (line in Coconut source)


    assert State.runState(runExceptT(failing(1)), 0) == (Left("too big"), 4)  #359 (line in Coconut source)
    assert unIO(runExceptT(runStateT(failing(1), 0))) == Left("too big")  #360 (line in Coconut source)

# a long run of them is still one action
    @do  #363 (line in Coconut source)
    async def long() -> T.Any:  #364 (line in Coconut source)
        await mapM_(lambda x: State.modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))), range(5000))  #365 (line in Coconut source)
        await tlift(say("end"))  #366 (line in Coconut source)
        return State.get  #367 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(long, None, {"T": lambda: T})  #363 (line in Coconut source)


    assert unIO(runStateT(long(), 0))[0] == sum(range(5000))  #369 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do_blocks_that_start_with_plain_actions)  #321 (line in Coconut source)
