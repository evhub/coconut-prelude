#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc9007ad4

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_typed_transformers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the types of monad transformers (which pyright checks), and what they do with placeholders."""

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

from prelude.base.classes import liftIO  #5 (line in Coconut source)
from prelude.base.classes import lift  #5 (line in Coconut source)
from prelude.base.classes import pure  #5 (line in Coconut source)
from prelude.base.do_notation import do  #6 (line in Coconut source)
from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.io import unIO  #7 (line in Coconut source)
from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.types import either  #8 (line in Coconut source)
from prelude.base.types import maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #9 (line in Coconut source)
from prelude.Control.Monad.Trans.Cont import Cont  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Cont import evalCont  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import Except  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import except_  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExcept  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import throwE  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import MaybeT  #19 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import hoistMaybe  #19 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #19 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import asks  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import RWS  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import runRWS  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.State import gets  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.State import modify  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.State import put  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import WriterT  #30 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  #30 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import tell  #30 (line in Coconut source)
import prelude.Control.Monad.Trans.RWS as R  #31 (line in Coconut source)


def _is_int(x: int) -> int:  #34 (line in Coconut source)
    return x  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_int)  #34 (line in Coconut source)


def _is_str(s: str) -> str:  #37 (line in Coconut source)
    return s  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_str)  #37 (line in Coconut source)


@do  #40 (line in Coconut source)
async def tick() -> StateT[int, IO, str]:  #41 (line in Coconut source)
    def _coconut_lambda_0(n: int):  #42 (line in Coconut source)
        return n + 1  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int})  #42 (line in Coconut source)



    n = await gets(_coconut_lambda_0)  #42 (line in Coconut source)
    await put(_is_int(n))  #43 (line in Coconut source)
    await liftIO(IO(lambda: None))  #44 (line in Coconut source)
    return pure(str(n))  #45 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(tick)  #40 (line in Coconut source)


@do  #48 (line in Coconut source)
async def ticks() -> StateT[int, IO, int]:  #49 (line in Coconut source)
    first = await tick()  #50 (line in Coconut source)
    second = await tick()  #51 (line in Coconut source)
    def _coconut_lambda_1(n: int):  #52 (line in Coconut source)
        return n * 2  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"int": lambda: int})  #52 (line in Coconut source)



    await modify(_coconut_lambda_1)  #52 (line in Coconut source)
    return pure(len(_is_str(first) + _is_str(second)))  #53 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(ticks)  #48 (line in Coconut source)


def test_state() -> None:  #56 (line in Coconut source)
    assert unIO(runStateT(ticks(), 8)) == (3, 20)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_state)  #56 (line in Coconut source)


@do  #60 (line in Coconut source)
async def port() -> ReaderT[T.Dict[str, str], Maybe, int]:  #61 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def _coconut_lambda_2(env: T.Dict[str, str]):  #62 (line in Coconut source)
        return _coconut_tail_call_of(env.get)("port", "")  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"T": lambda: T, "str": lambda: str})  #62 (line in Coconut source)



    text = await asks(_coconut_lambda_2)  #62 (line in Coconut source)
    n = await lift(Just(int(text)) if text.isdigit() else nothing)  #63 (line in Coconut source)
    return pure(_is_int(n))  #64 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(port)  #60 (line in Coconut source)


def test_reader() -> None:  #67 (line in Coconut source)
    assert (  #68 (line in Coconut source)
        runReaderT(port(), {"port": "80"}) == Just(80)  #69 (line in Coconut source)
        and runReaderT(port(), {}) == nothing)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reader)  #67 (line in Coconut source)


@do  #74 (line in Coconut source)
async def halves(n: int) -> WriterT[str, Maybe, int]:  #75 (line in Coconut source)
    await tell(f"{n} ")  #76 (line in Coconut source)
    if n % 2:  #77 (line in Coconut source)
        return pure(n)  #78 (line in Coconut source)
    rest = await halves(n // 2)  #79 (line in Coconut source)
    return pure(_is_int(rest))  #80 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(halves)  #74 (line in Coconut source)


@do  #83 (line in Coconut source)
async def positive(n: int) -> Except[str, int]:  #84 (line in Coconut source)
    checked = await except_(Right(n) if n else Left("zero"))  #85 (line in Coconut source)
    if checked < 0:  #86 (line in Coconut source)
        return throwE("negative")  #87 (line in Coconut source)
    return pure(_is_int(checked))  #88 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(positive)  #83 (line in Coconut source)


@do  #91 (line in Coconut source)
async def first_word(s: str) -> MaybeT[IO, str]:  #92 (line in Coconut source)
    word = await hoistMaybe(Just(s.split()[0]) if s.split() else nothing)  #93 (line in Coconut source)
    return pure(_is_str(word).upper())  #94 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(first_word)  #91 (line in Coconut source)


def test_writer_except_maybe() -> None:  #97 (line in Coconut source)
    assert maybe(None, ident, runWriterT(halves(12))) == (3, "12 6 3 ")  #98 (line in Coconut source)
    assert [runExcept(positive(n)) for n in (0, -1, 2)] == [  #99 (line in Coconut source)
        Left("zero"), Left("negative"), Right(2)]  #100 (line in Coconut source)
    assert [unIO(runMaybeT(first_word(s))) for s in ("", "ab c")] == [  #102 (line in Coconut source)
        nothing, Just("AB")]  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_writer_except_maybe)  #97 (line in Coconut source)


@do  #107 (line in Coconut source)
async def counted(word: str) -> RWS[int, T.List[str], int, bool]:  #108 (line in Coconut source)
    def _coconut_lambda_3(limit: int):  #109 (line in Coconut source)
        return limit  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"int": lambda: int})  #109 (line in Coconut source)



    limit = await R.asks(_coconut_lambda_3)  #109 (line in Coconut source)
    await R.tell([word,])  #110 (line in Coconut source)
    def _coconut_lambda_4(n: int):  #111 (line in Coconut source)
        return n + len(word)  #111 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, lambda: {"int": lambda: int})  #111 (line in Coconut source)



    await R.modify(_coconut_lambda_4)  #111 (line in Coconut source)
    def _coconut_lambda_5(n: int):  #112 (line in Coconut source)
        return n  #112 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None, lambda: {"int": lambda: int})  #112 (line in Coconut source)



    total = await R.gets(_coconut_lambda_5)  #112 (line in Coconut source)
    return pure(total < _is_int(limit))  #113 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(counted)  #107 (line in Coconut source)


@do  #116 (line in Coconut source)
async def both() -> Cont[T.Any, int]:  #117 (line in Coconut source)
    x: int = await pure(1)  #118 (line in Coconut source)
    return pure(x + 1)  #119 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(both)  #116 (line in Coconut source)


def test_rws_cont() -> None:  #122 (line in Coconut source)
    assert runRWS(counted("abc"), 5, 1) == (True, 4, ["abc",]) and evalCont(both()) == 2  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rws_cont)  #122 (line in Coconut source)


@do  #126 (line in Coconut source)
async def safe_div(x: int, y: int) -> StateT[int, Either[str, T.Any], int]:  #127 (line in Coconut source)
    if y == 0:  #128 (line in Coconut source)
        return throwError("division by zero")  #129 (line in Coconut source)
    return pure(x // y)  #130 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(safe_div)  #126 (line in Coconut source)


def test_eliminating_placeholders() -> None:  #133 (line in Coconut source)
    # an inner monad that nothing has decided is still one of these
    results = [either(ident, str, evalStateT(safe_div(7, y), 0)) for y in (2, 0)]  #135 (line in Coconut source)
    assert results == ["3", "division by zero"]  #136 (line in Coconut source)
    assert (  #137 (line in Coconut source)
        maybe(0, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), pure(1)) == 2  #138 (line in Coconut source)
        and maybe(0, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (evalStateT)(lift(Just(1)), 0)) == 2)  #139 (line in Coconut source)
    assert (  #141 (line in Coconut source)
        either(len, ident, pure(5)) == 5  #142 (line in Coconut source)
        and unIO(runExceptT(ExceptT(IO(lambda: Left("e"))))) == Left("e"))  #143 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_eliminating_placeholders)  #133 (line in Coconut source)
