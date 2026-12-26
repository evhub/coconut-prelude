#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4c917bfc

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_accum_select.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the Accum and Select monad transformers."""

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

from prelude.base.types import Just  #5 (line in Coconut source)
from prelude.base.types import nothing  #5 (line in Coconut source)
from prelude.base.classes import pure  #6 (line in Coconut source)
from prelude.base.classes import bind  #6 (line in Coconut source)
from prelude.base.classes import seqM  #6 (line in Coconut source)
from prelude.base.classes import mempty  #6 (line in Coconut source)
from prelude.base.classes import empty  #6 (line in Coconut source)
from prelude.base.classes import alt  #6 (line in Coconut source)
from prelude.base.classes import liftIO  #6 (line in Coconut source)
from prelude.base.classes import lift  #6 (line in Coconut source)
from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.foldable import mapM_  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.io import putStrLn  #9 (line in Coconut source)
from prelude.Control.Monad.Accum import add  #10 (line in Coconut source)
from prelude.Control.Monad.Accum import look  #10 (line in Coconut source)
from prelude.Control.Monad.Accum import looks  #10 (line in Coconut source)
from prelude.Control.Monad.Accum import accum  #10 (line in Coconut source)
from prelude.Control.Monad.Accum import runAccum  #10 (line in Coconut source)
from prelude.Control.Monad.Accum import runAccumT  #10 (line in Coconut source)
from prelude.Control.Monad.Accum import evalAccumT  #10 (line in Coconut source)
from prelude.Control.Monad.Accum import execAccum  #10 (line in Coconut source)
from prelude.Control.Monad.Accum import execAccumT  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import AccumT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import accumToStateT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import readerToAccumT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import writerToAccumT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import mapAccumT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Cont import evalContT  #28 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #29 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import MaybeT  #29 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import asks  #30 (line in Coconut source)
from prelude.Control.Monad.Trans.Select import SelectT  #31 (line in Coconut source)
from prelude.Control.Monad.Trans.Select import select  #31 (line in Coconut source)
from prelude.Control.Monad.Trans.Select import runSelect  #31 (line in Coconut source)
from prelude.Control.Monad.Trans.Select import runSelectT  #31 (line in Coconut source)
from prelude.Control.Monad.Trans.Select import selectToContT  #31 (line in Coconut source)
from prelude.Control.Monad.Trans.Select import mapSelectT  #31 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #39 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import tell  #40 (line in Coconut source)
from prelude.Data.Monoid import Sum  #41 (line in Coconut source)
from prelude.tests.helpers import raised  #42 (line in Coconut source)


@do  #45 (line in Coconut source)
async def fresh(name: str) -> AccumT:  #46 (line in Coconut source)
    """Add a name, with primes if it's already taken."""  #47 (line in Coconut source)
    taken = await look  #48 (line in Coconut source)
    unused = next(dropwhile((_coconut_complex_partial(_coconut_in, {1: taken}, 2, ())), (name + "'" * i for i in count())))  #49 (line in Coconut source)
    await add([unused,])  #50 (line in Coconut source)
    return pure(unused)  #51 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(fresh)  #45 (line in Coconut source)


@do  #54 (line in Coconut source)
async def three() -> AccumT:  #55 (line in Coconut source)
    return pure((await fresh("x"), await fresh("y"), await fresh("x")))  #56 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(three)  #54 (line in Coconut source)


def test_accum() -> None:  #59 (line in Coconut source)
    assert runAccum(three(), ["y",]) == (("x", "y'", "x'"), ["x", "y'", "x'"])  #60 (line in Coconut source)
    assert runAccum(looks(len), "abc") == (3, mempty)  #61 (line in Coconut source)
    assert execAccum((seqM)(accum(lambda w: (w, w + "!")), add("?")), "a") == "a!?"  #62 (line in Coconut source)
    assert unIO(execAccumT((bind)(liftIO(IO(lambda: 1)), (lambda x: add([x,]))), [])) == [1,]  #63 (line in Coconut source)
    assert runAccumT((seqM)(add("a"), lift(nothing)), "") == nothing  #64 (line in Coconut source)
    assert runAccumT((alt)(empty, add("a")), "").val[1] == "a"  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_accum)  #59 (line in Coconut source)


def test_accum_conversions() -> None:  #68 (line in Coconut source)
    assert runStateT(accumToStateT((seqM)(add([2,]), look)), [1,]).val == ([1, 2], [1, 2])  #69 (line in Coconut source)
    assert (  #70 (line in Coconut source)
        runAccum(  #71 (line in Coconut source)
            (bind)(readerToAccumT(asks(len)), (lambda n: writerToAccumT(tell([n,])))), [0, 0])  #72 (line in Coconut source)
        == ((), [2,]))  #74 (line in Coconut source)
    assert evalAccumT(mapAccumT(ident, (seqM)(add([1,]), look)), [0,]) == pure([0, 1])  #76 (line in Coconut source)
    # lifted through another transformer
    assert (  #78 (line in Coconut source)
        runAccum(runMaybeT((seqM)((seqM)(add([1,]), MaybeT(pure(nothing))), add([2,]))), [])  #79 (line in Coconut source)
        == (nothing, [1,]))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_accum_conversions)  #68 (line in Coconut source)


def test_accum_stack_safety() -> None:  #84 (line in Coconut source)
    n = 5000  #85 (line in Coconut source)
    assert execAccum(mapM_(lambda _: add(Sum(1)), range(n)), Sum(0)) == Sum(n)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_accum_stack_safety)  #84 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #89 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def minimize(options: _coconut.typing.Sequence[_coconut_typevar_A_0]) -> SelectT[T.Any, T.Any, _coconut_typevar_A_0]:  #89 (line in Coconut source)
    return _coconut_tail_call_of(select)(  #89 (line in Coconut source)
        lambda score: min(options, key=score))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimize)  #89 (line in Coconut source)


@do  #94 (line in Coconut source)
async def closest() -> SelectT[T.Any, T.Any, (_coconut.typing.Tuple[int, int])]:  #95 (line in Coconut source)
    x = await minimize(range(10))  #96 (line in Coconut source)
    y = await minimize(range(10))  #97 (line in Coconut source)
    return pure((x, y))  #98 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(closest)  #94 (line in Coconut source)


def test_select() -> None:  #101 (line in Coconut source)
    if TYPE_CHECKING:  #102 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(abs(x * y - 42)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #102 (line in Coconut source)
    else:  #102 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #102 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #102 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #102 (line in Coconut source)
                x = _coconut_sentinel  #102 (line in Coconut source)
                y = _coconut_sentinel  #102 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #102 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #102 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #102 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #102 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #102 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[1]  #102 (line in Coconut source)
            if _coconut_match_kwargs:  #102 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
            x = _coconut_match_set_name_x  #102 (line in Coconut source)
            y = _coconut_match_set_name_y  #102 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #102 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #102 (line in Coconut source)
            return abs(x * y - 42)  #102 (line in Coconut source)

    assert runSelect(closest(), ((lambda _coconut_lambda_arg_0: ([(abs(x * y - 42)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)) == (6, 7)  #102 (line in Coconut source)
    assert runSelect((bind)(minimize([1, 2, 3]), (lambda x: pure(-x))), ident) == -3  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_select)  #101 (line in Coconut source)


@do  #106 (line in Coconut source)
async def satisfy(n: int) -> SelectT[T.Any, T.Any, T.Tuple[bool, ...]]:  #107 (line in Coconut source)
    """An assignment of n variables that satisfies the score, if there is one."""  #108 (line in Coconut source)
    if n == 0:  #109 (line in Coconut source)
        return pure(())  #110 (line in Coconut source)
    x = await select(lambda score: score(True))  #111 (line in Coconut source)
    return (bind)(satisfy(n - 1), (lambda xs: pure((x, *xs))))  #112 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #106 (line in Coconut source)


def test_select_sat() -> None:  #115 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #116 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)
        if TYPE_CHECKING:  #116 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #116 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #116 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #116 (line in Coconut source)
            a = _coconut_sentinel  #116 (line in Coconut source)
            b = _coconut_sentinel  #116 (line in Coconut source)
            c = _coconut_sentinel  #116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, b, c))', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_args[0]  #116 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 3)):  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, b, c))', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_match_temp_1[0]  #116 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_match_temp_1[1]  #116 (line in Coconut source)
        _coconut_match_set_name_c = _coconut_match_temp_1[2]  #116 (line in Coconut source)
        if _coconut_match_kwargs:  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, b, c))', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)
        a = _coconut_match_set_name_a  #116 (line in Coconut source)
        b = _coconut_match_set_name_b  #116 (line in Coconut source)
        c = _coconut_match_set_name_c  #116 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #116 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b, c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)
        return (a or b) and not (a and c) and (c or not b) and (b or c)  #116 (line in Coconut source)

    formula = _coconut_lambda_1  #116 (line in Coconut source)
    solution = runSelect(satisfy(3), formula)  #117 (line in Coconut source)
    assert solution == (False, True, True)  #118 (line in Coconut source)
    assert formula(solution)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_select_sat)  #115 (line in Coconut source)


def test_selectT_effects(capsys: T.Any) -> None:  #122 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def verbose(score: T.Any) -> IO[bool]:  #123 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(putStrLn("trying"), score(True))  #124 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(verbose, None, lambda: {"T": lambda: T, "IO": lambda: IO, "bool": lambda: bool})  #123 (line in Coconut source)


    prog = (bind)(SelectT(verbose), (lambda x: pure(not x)))  #126 (line in Coconut source)
    assert unIO(runSelectT(prog, pure)) is True  #127 (line in Coconut source)
    assert capsys.readouterr().out == "trying\n"  #128 (line in Coconut source)
    assert unIO(runSelectT(liftIO(IO(lambda: 3)), pure)) == 3  #129 (line in Coconut source)
    assert runSelectT(lift(Just(1)), pure) == Just(1)  #130 (line in Coconut source)
    assert unIO(evalContT(selectToContT(minimize([3, 1, 2])))) == 1  #131 (line in Coconut source)
    assert unIO(runSelectT(mapSelectT(ident, minimize([3, 1])), pure)) == 1  #132 (line in Coconut source)
    assert "expected no effects" in str(  #133 (line in Coconut source)
        raised(lambda: runSelect(liftIO(IO(lambda: 3)), ident)))  #134 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_selectT_effects)  #122 (line in Coconut source)
