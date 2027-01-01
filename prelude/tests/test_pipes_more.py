#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9fd106d8

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_pipes_more.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of the packages around Pipes: Parse, Group, Safe, Concurrent, ByteString, Text, Attoparsec, and Extras."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import gc  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)
from pathlib import Path  #5 (line in Coconut source)

from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import liftA2  #8 (line in Coconut source)
from prelude.base.classes import lift  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import readFile  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #12 (line in Coconut source)
from prelude.Control.Exception import MaskedInterruptible  #13 (line in Coconut source)
from prelude.Control.Exception import Unmasked  #13 (line in Coconut source)
from prelude.Control.Exception import getMaskingState  #13 (line in Coconut source)
from prelude.Control.Exception import try_  #13 (line in Coconut source)
from prelude.Control.Lens import over  #16 (line in Coconut source)
from prelude.Control.Lens import view  #16 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #17 (line in Coconut source)
from prelude.Control.Monad.State import modify  #18 (line in Coconut source)
from prelude.Control.Monad.State import runState  #18 (line in Coconut source)
from prelude.Data.Functor.Contravariant import contramap  #19 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #20 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #21 (line in Coconut source)
from prelude.Data.IORef import newIORef  #21 (line in Coconut source)
from prelude.Data.IORef import readIORef  #21 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #21 (line in Coconut source)
import prelude.Pipes.Concurrent as C  #22 (line in Coconut source)
import prelude.Pipes.Group as G  #23 (line in Coconut source)
import prelude.Pipes.Parse as PP  #24 (line in Coconut source)
import prelude.Pipes.Prelude as P  #25 (line in Coconut source)
import prelude.Pipes.Safe as S  #26 (line in Coconut source)
import prelude.Pipes.Safe.Prelude as SP  #27 (line in Coconut source)
from prelude.Pipes import Producer  #28 (line in Coconut source)
from prelude.Pipes import await_  #28 (line in Coconut source)
from prelude.Pipes import each  #28 (line in Coconut source)
from prelude.Pipes import runEffect  #28 (line in Coconut source)
from prelude.Pipes import yield_  #28 (line in Coconut source)
from prelude.Pipes import _coconut_op_U3e_U2d_U3e  #28 (line in Coconut source)
from prelude.tests.helpers import raised  #29 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def _listed(p: Producer[T.Any, T.Any]) -> T.Any:  #32 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(P.toListM_(p))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listed)  #32 (line in Coconut source)


def _parsed(parser: T.Any, xs: T.Any) -> T.Any:  #35 (line in Coconut source)
    """What a parser gives, and what's left."""  #36 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_rest_0 = runIdentity(PP.runStateT(parser, each(xs)))  #38 (line in Coconut source)


    # Pipes.Parse:


    return (_coconut_where_x_0, list(P.toList(_coconut_where_rest_0)))  #37 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #35 (line in Coconut source)


def test_draw() -> None:  #44 (line in Coconut source)
    @do  #45 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"PP": lambda: not TYPE_CHECKING and PP, "int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T})  #46 (line in Coconut source)
    async def both() -> PP.Parser[int, T.Any]:  #46 (line in Coconut source)
        x = await PP.draw  #47 (line in Coconut source)
        y = await PP.peek  #48 (line in Coconut source)
        z = await PP.skip  #49 (line in Coconut source)
        end = await PP.isEndOfInput  #50 (line in Coconut source)
        await PP.unDraw(9)  #51 (line in Coconut source)
        return pure((x, y, z, end))  #52 (line in Coconut source)


    assert _parsed(both(), [1, 2, 3]) == ((Just(1), Just(2), True, False), [9, 3])  #54 (line in Coconut source)
    assert _parsed(both(), [1, 2]) == ((Just(1), Just(2), True, True), [9,])  #55 (line in Coconut source)
    assert _parsed(both(), []) == ((nothing, nothing, False, True), [9,])  #56 (line in Coconut source)
    assert _parsed(PP.drawAll, [1, 2]) == ([1, 2], [])  #57 (line in Coconut source)
    assert _parsed(PP.skipAll, [1, 2]) == ((), [])  #58 (line in Coconut source)
    assert _parsed(PP.foldAll((_coconut.operator.add), 1, str), range(4)) == ("7", [])  #59 (line in Coconut source)
    assert _parsed(  #60 (line in Coconut source)
        PP.foldAllM(lambda x, y: pure(x - y), pure(10), _coconut_base_compose(str, (pure, 0, False))), range(4)  #61 (line in Coconut source)
        ) == ("4", [])  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_draw)  #44 (line in Coconut source)


def test_splitting() -> None:  #65 (line in Coconut source)
    def parts(l: T.Any, xs: T.Any) -> T.Any:  #66 (line in Coconut source)
        _coconut_where_first_0, _coconut_where_rest_1 = _listed(view(l, each(xs)))  #68 (line in Coconut source)

        return (list(_coconut_where_first_0), list(P.toList(_coconut_where_rest_1)))  #67 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parts, None, lambda: {"T": lambda: T})  #66 (line in Coconut source)


    assert parts(PP.splitAt(2), [1, 2, 3]) == ([1, 2], [3,])  #70 (line in Coconut source)
    assert parts(PP.splitAt(0), [1, 2, 3]) == ([], [1, 2, 3])  #71 (line in Coconut source)
    assert parts(PP.splitAt(5), [1, 2, 3]) == ([1, 2, 3], [])  #72 (line in Coconut source)
    assert parts(PP.span((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ()))), [1, 2, 3, 1]) == ([1, 2], [3, 1])  #73 (line in Coconut source)
    assert parts(PP.span((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ()))), [1, 2]) == ([1, 2], [])  #74 (line in Coconut source)
    assert parts(PP.group, [1, 1, 2, 1]) == ([1, 1], [2, 1])  #75 (line in Coconut source)
    assert parts(PP.group, []) == ([], [])  #76 (line in Coconut source)
    assert list(P.toList(  #77 (line in Coconut source)
        over(PP.splitAt(2), lambda p: (_coconut_op_U3e_U2d_U3e)(p, P.map((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())))), each([1, 2, 3]))  #78 (line in Coconut source)
        )) == [10, 20, 3]  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_splitting)  #65 (line in Coconut source)


def test_zoom() -> None:  #82 (line in Coconut source)
    @do  #83 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"PP": lambda: not TYPE_CHECKING and PP, "int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T})  #84 (line in Coconut source)
    async def sums() -> PP.Parser[int, T.Any]:  #84 (line in Coconut source)
        first = await PP.zoom(PP.splitAt(3), PP.foldAll((_coconut.operator.add), 0, ident))  #85 (line in Coconut source)
        second = await PP.zoom(PP.splitAt(2), PP.draw)  #86 (line in Coconut source)
        rest = await PP.drawAll  #87 (line in Coconut source)
        return pure((first, second, rest))  #88 (line in Coconut source)


    assert _parsed(sums(), range(6)) == ((3, Just(3), [4, 5]), [])  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zoom)  #82 (line in Coconut source)


def test_to_parser() -> None:  #93 (line in Coconut source)
    @do  #94 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #95 (line in Coconut source)
    async def two() -> T.Any:  #95 (line in Coconut source)
        x = await await_  #96 (line in Coconut source)
        y = await await_  #97 (line in Coconut source)
        return pure((x, y))  #98 (line in Coconut source)


    assert _parsed(PP.toParser(two()), [1, 2, 3]) == ((Just(1), Just(2)), [3,])  #100 (line in Coconut source)
    assert _parsed(PP.toParser(two()), [1,]) == ((Just(1), nothing), [])  #101 (line in Coconut source)
    collect = P.mapM_(lambda x: modify(lambda xs: [*xs, x]))  #102 (line in Coconut source)
    assert runState(PP.runStateT(PP.toParser_(collect), each([1, 2, 3])), [])[1] == (  #103 (line in Coconut source)
        [1, 2, 3])  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_to_parser)  #93 (line in Coconut source)


def test_parsed() -> None:  #108 (line in Coconut source)
    @do  #109 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"PP": lambda: not TYPE_CHECKING and PP, "int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T})  #110 (line in Coconut source)
    async def pair() -> PP.Parser[int, T.Any]:  #110 (line in Coconut source)
        x: T.Any = await PP.draw  #111 (line in Coconut source)
        y: T.Any = await PP.draw  #112 (line in Coconut source)
        return pure(Right((x.x, y.x)) if y != nothing else Left(x))  #113 (line in Coconut source)


    pairs, (why, rest) = _listed(PP.parsed(pair(), each(range(5))))  #115 (line in Coconut source)
    assert (list(pairs), why, list(P.toList(rest))) == ([(0, 1), (2, 3)], Just(4), [])  #116 (line in Coconut source)
    until_two = PP.draw.__fmap__(_coconut.operator.methodcaller("__bind__", lambda x: Just(x) if x != 2 else nothing))  #117 (line in Coconut source)
    xs, left = _listed(PP.parsed_(until_two, each(range(5))))  #118 (line in Coconut source)
    assert (list(xs), list(P.toList(left))) == ([0, 1], [3, 4])  #119 (line in Coconut source)
    assert list(P.toList((_coconut_op_U3e_U2d_U3e)(each(range(5)), PP.parseForever_(PP.draw)))) == [  #120 (line in Coconut source)
        0,  #121 (line in Coconut source)
        1,  #122 (line in Coconut source)
        2,  #123 (line in Coconut source)
        3,  #124 (line in Coconut source)
        4]  #125 (line in Coconut source)
    assert list(P.toList((_coconut_op_U3e_U2d_U3e)(each(range(7)), PP.parseForever(pair())))) == [  #127 (line in Coconut source)
        (0, 1),  #128 (line in Coconut source)
        (2, 3),  #129 (line in Coconut source)
        (4, 5)]  #130 (line in Coconut source)


# Pipes.Group:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsed)  #108 (line in Coconut source)


def _groups(groups: T.Any) -> _coconut.typing.Sequence[T.Any]:  #137 (line in Coconut source)
    return list(P.toList(G.folds(lambda xs, x: [*xs, x], [], ident, groups)))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_groups)  #137 (line in Coconut source)


def test_groups() -> None:  #141 (line in Coconut source)
    letters = each("aaabccdd")  #142 (line in Coconut source)
    assert _groups(view(G.groups, letters)) == [["a",] * 3, ["b",], ["c",] * 2, ["d",] * 2]  #143 (line in Coconut source)
    assert _groups(view(G.groups, each(""))) == []  #144 (line in Coconut source)
    climbing = lambda x, y: x <= y  #145 (line in Coconut source)
    numbers = each([2, 3, 1, 4, 2, 5])  #146 (line in Coconut source)
    assert _groups(view(G.groupsBy(climbing), numbers)) == [[2, 3], [1, 4, 2, 5]]  #147 (line in Coconut source)
    assert _groups(view(G.groupsBy_(climbing), numbers)) == [[2, 3], [1, 4], [2, 5]]  #148 (line in Coconut source)
    assert _groups(view(G.chunksOf(2), each(range(5)))) == [[0, 1], [2, 3], [4,]]  #149 (line in Coconut source)
    assert list(P.toList(over(G.groups, _coconut_partial(G.takes_, 3), letters))) == [*"aaabcc",]  #150 (line in Coconut source)
    assert list(P.toList(over(G.groups, _coconut_partial(G.takes, 3), letters))) == [*"aaabcc",]  #151 (line in Coconut source)
    assert list(P.toList(over(G.groups, _coconut_partial(G.drops, 1), letters))) == [*"bccdd",]  #152 (line in Coconut source)
    assert list(P.toList(over(G.groups, _coconut_partial(G.drops, 9), letters))) == []  #153 (line in Coconut source)
    assert "".join(P.toList(  #154 (line in Coconut source)
        G.intercalates(yield_("-"), view(G.groups, letters))  #155 (line in Coconut source)
        )) == "aaa-b-cc-dd"  #156 (line in Coconut source)
    upper = lambda group: (_coconut_op_U3e_U2d_U3e)(group, P.map(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper"))))  #157 (line in Coconut source)
    assert "".join(P.toList(  #158 (line in Coconut source)
        over(G.groups, _coconut_partial(over, G.individually, upper), letters)  #159 (line in Coconut source)
        )) == "AAABCCDD"  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_groups)  #141 (line in Coconut source)


def test_folds_of_groups() -> None:  #163 (line in Coconut source)
    chunks = view(G.chunksOf(2), each(range(5)))  #164 (line in Coconut source)
    assert list(P.toList(G.folds((_coconut.operator.add), 0, ident, chunks))) == [1, 5, 4]  #165 (line in Coconut source)
    assert list(P.toList(  #166 (line in Coconut source)
        G.foldsM(lambda x, y: pure(x + y), pure(0), _coconut_base_compose(str, (pure, 0, False)), chunks)  #167 (line in Coconut source)
        )) == ["1", "5", "4"]  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_folds_of_groups)  #163 (line in Coconut source)


def test_long_streams() -> None:  #171 (line in Coconut source)
    n = 20000  #172 (line in Coconut source)
    assert sum(P.toList(G.concats(view(G.groups, each(range(n)))))) == sum(range(n))  #173 (line in Coconut source)
    assert (len)(_listed(view(PP.span((_coconut_complex_partial(_coconut.operator.lt, {1: n}, 2, ()))), each(range(n + 1))))[0]) == n  #174 (line in Coconut source)
    assert _parsed(PP.zoom(PP.splitAt(n), PP.drawAll), range(n + 1))[1] == [n,]  #175 (line in Coconut source)


# Pipes.Safe:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_streams)  #171 (line in Coconut source)


def _runs(effect: T.Any) -> (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[str]]):  #181 (line in Coconut source)
    """What an effect over a SafeT gives, and what it logged."""  #182 (line in Coconut source)
    log = unIO(newIORef([]))  #183 (line in Coconut source)
    result = unIO(try_(S.runSafeT(runEffect(effect(  #184 (line in Coconut source)
        lambda x: modifyIORef(log, lambda xs: [*xs, x]))))))  #185 (line in Coconut source)
    return result, unIO(readIORef(log))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_runs)  #181 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def _numbers(say: T.Any) -> Producer[int, T.Any]:  #190 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(S.bracket_(say("open"), say("close"), each(range(3))), lift(  #191 (line in Coconut source)
        liftIO(say("after"))))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbers)  #190 (line in Coconut source)


def test_brackets() -> None:  #196 (line in Coconut source)
    shown = lambda say: P.mapM_(lambda x: liftIO(say(str(x))))  #197 (line in Coconut source)
    assert _runs(lambda say: (_coconut_op_U3e_U2d_U3e)(_numbers(say), shown(say))) == (  #198 (line in Coconut source)
        Right(()), ["open", "0", "1", "2", "close", "after"])  #199 (line in Coconut source)
    # (something else is done first)
    assert _runs(lambda say: (_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(_numbers(say), P.take(1)), shown(say))) == (  #202 (line in Coconut source)
        Right(()), ["open", "0", "close"])  #203 (line in Coconut source)
    # (something else fails)
    failing = lambda say: P.mapM_(  #206 (line in Coconut source)
        lambda x: throwM(ValueError(x)) if x == 1 else liftIO(say(str(x))))  #207 (line in Coconut source)
    result, log = _runs(lambda say: (_coconut_op_U3e_U2d_U3e)(_numbers(say), failing(say)))  #209 (line in Coconut source)
    assert (_coconut.isinstance)(result.x, ValueError) and log == ["open", "0", "close"]  #210 (line in Coconut source)
    # (something inside of it fails)
    result_in, log_in = _runs(lambda say: S.bracket_(  #212 (line in Coconut source)
        say("open"), say("close"), lift(throwM(KeyError("x")))))  #213 (line in Coconut source)
    assert (_coconut.isinstance)(result_in.x, KeyError) and log_in == ["open", "close"]  #215 (line in Coconut source)
    # (it's only closed if there's an error)
    assert _runs(lambda say: S.bracketOnError(say("open"), lambda _: say("close"), pure)) == (  #217 (line in Coconut source)
        Right(()), ["open",])  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_brackets)  #196 (line in Coconut source)


def test_finalizers() -> None:  #222 (line in Coconut source)
    @do  #223 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #224 (line in Coconut source)
    async def both(say: T.Any) -> T.Any:  #224 (line in Coconut source)
        key = await S.register(say("one"))  #225 (line in Coconut source)
        await S.register(say("two"))  #226 (line in Coconut source)
        await S.register(throwM(ValueError("three")))  #227 (line in Coconut source)
        await S.register(say("four"))  #228 (line in Coconut source)
        return S.release(key)  #229 (line in Coconut source)


    result, log = _runs(lambda say: lift(both(say)))  #231 (line in Coconut source)
    assert (_coconut.isinstance)(result.x, ValueError) and log == ["four", "two"]  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_finalizers)  #222 (line in Coconut source)


def test_catching_in_proxies() -> None:  #235 (line in Coconut source)
    @do  #236 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Producer": lambda: not TYPE_CHECKING and Producer, "int": lambda: not TYPE_CHECKING and int, "str": lambda: not TYPE_CHECKING and str})  #237 (line in Coconut source)
    async def failing() -> Producer[int, str]:  #237 (line in Coconut source)
        await yield_(1)  #238 (line in Coconut source)
        await yield_(2)  #239 (line in Coconut source)
        await lift(throwM(ValueError("three")))  #240 (line in Coconut source)
        await yield_(4)  #241 (line in Coconut source)
        return pure("done")  #242 (line in Coconut source)


    @_coconut_tco  #244 (line in Coconut source)
    def caught(err: ValueError) -> Producer[int, str]:  #244 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(yield_(10), pure(str(err)))  #245 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(caught, None, lambda: {"ValueError": lambda: ValueError, "Producer": lambda: Producer, "int": lambda: int, "str": lambda: str})  #244 (line in Coconut source)


    assert unIO(P.toListM_(S.catchP(failing(), caught))) == ([1, 2, 10], "three")  #247 (line in Coconut source)
    numbers, result = unIO(P.toListM_(S.tryP(failing())))  #248 (line in Coconut source)
    assert numbers == [1, 2] and (_coconut.isinstance)(result.x, ValueError)  #249 (line in Coconut source)
    assert ((_coconut.isinstance)(  #250 (line in Coconut source)
        raised(lambda: unIO(P.toListM_(S.tryP(failing(), KeyError)))),  #251 (line in Coconut source)
        ValueError))  #252 (line in Coconut source)

    @_coconut_tco  #255 (line in Coconut source)
    def bad(x: int) -> T.Any:  #255 (line in Coconut source)
        return _coconut_tail_call_of(throwM)(ValueError(x))  #255 (line in Coconut source)

    # (not what comes after it)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(bad, None, lambda: {"int": lambda: int, "T": lambda: T})  #255 (line in Coconut source)


    effect = (_coconut_op_U3e_U2d_U3e)(S.tryP(each([1, 2])), P.mapM_(bad))  #258 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(runEffect(effect))), ValueError)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catching_in_proxies)  #235 (line in Coconut source)


def test_masking_proxies() -> None:  #262 (line in Coconut source)
    @do  #263 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Producer": lambda: not TYPE_CHECKING and Producer, "T": lambda: not TYPE_CHECKING and T, "Unit": lambda: not TYPE_CHECKING and Unit})  #264 (line in Coconut source)
    async def states() -> Producer[T.Any, Unit]:  #264 (line in Coconut source)
        await S.mask(lambda restore:  #265 (line in Coconut source)
            ((seqM)((seqM)(_state, restore((seqM)(_state, _state))), _state)))  #266 (line in Coconut source)
        return _state  #268 (line in Coconut source)


    _state = (bind)(lift(liftIO(getMaskingState)), yield_)  #270 (line in Coconut source)
    masked, unmasked = MaskedInterruptible(), Unmasked()  #271 (line in Coconut source)
    assert unIO(P.toListM(states())) == [masked, unmasked, unmasked, masked, unmasked]  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_masking_proxies)  #262 (line in Coconut source)


def test_safe_files(tmp_path: Path) -> None:  #275 (line in Coconut source)
    notes, copy = str(tmp_path / "notes"), str(tmp_path / "copy")  #276 (line in Coconut source)
    unIO(S.runSafeT(runEffect((_coconut_op_U3e_U2d_U3e)(each(["a", "b", "c"]), SP.writeFile(notes)))))  #277 (line in Coconut source)
    unIO(S.runSafeT(runEffect((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(  #278 (line in Coconut source)
        SP.readFile(notes), P.take(2)), P.map(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")))), SP.writeFile(copy)))))  #279 (line in Coconut source)
    assert unIO(readFile(copy)) == "A\nB\n"  #281 (line in Coconut source)
    assert unIO(runEffect(S.runSafeP((_coconut_op_U3e_U2d_U3e)(SP.readFile(notes), P.drain)))) == ()  #282 (line in Coconut source)


# Pipes.Concurrent:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_safe_files)  #275 (line in Coconut source)


def test_mailboxes() -> None:  #288 (line in Coconut source)
    @do  #289 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #290 (line in Coconut source)
    async def through(buffer: T.Any, xs: T.Any) -> IO[T.Any]:  #290 (line in Coconut source)
        box = await C.spawn(buffer)  #291 (line in Coconut source)
        await runEffect((_coconut_op_U3e_U2d_U3e)(each(xs), C.toMailbox(box)))  #292 (line in Coconut source)
        first = await atomically(C.recv_(box))  #293 (line in Coconut source)
        second = await atomically(C.recv_(box))  #294 (line in Coconut source)
        return pure((first, second))  #295 (line in Coconut source)


    assert unIO(through(C.unbounded, [1, 2, 3])) == (Just(1), Just(2))  #297 (line in Coconut source)
    assert unIO(through(C.bounded(2), [1, 2])) == (Just(1), Just(2))  #298 (line in Coconut source)
    assert unIO(through(C.latest(0), [1, 2, 3])) == (Just(3), Just(3))  #299 (line in Coconut source)
    assert unIO(through(C.newest(2), [1, 2, 3])) == (Just(2), Just(3))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mailboxes)  #288 (line in Coconut source)


def test_with_buffer() -> None:  #303 (line in Coconut source)
    for_sizes = [C.unbounded, C.bounded(1), C.bounded(7)]  #304 (line in Coconut source)
    assert [  #305 (line in Coconut source)
        unIO(C.withBuffer(  #306 (line in Coconut source)
            buffer,  #307 (line in Coconut source)
            lambda out: runEffect((_coconut_op_U3e_U2d_U3e)(each(range(100)), C.toOutput(out))),  #308 (line in Coconut source)
            lambda into: P.toListM(C.fromInput(into))  #309 (line in Coconut source)
        )) for buffer in for_sizes  #310 (line in Coconut source)
        ] == [((), list(range(100))),] * 3  #311 (line in Coconut source)
    # (the reader is done first)
    assert unIO(C.withBuffer(  #313 (line in Coconut source)
        C.bounded(1),  #314 (line in Coconut source)
        lambda out: runEffect((_coconut_op_U3e_U2d_U3e)(each(count()), C.toOutput(out))),  #315 (line in Coconut source)
        lambda into: P.toListM((_coconut_op_U3e_U2d_U3e)(C.fromInput(into), P.take(3)))  #316 (line in Coconut source)
        )) == ((), [0, 1, 2])  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_with_buffer)  #303 (line in Coconut source)


def test_sealed_when_unused() -> None:  #320 (line in Coconut source)
    """A mailbox ends once nobody has its other side any more."""  #321 (line in Coconut source)

    @do  #323 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #324 (line in Coconut source)
    async def go() -> IO[T.Any]:  #324 (line in Coconut source)
        box = await C.spawn(C.unbounded)  #325 (line in Coconut source)
        refs = await newIORef([box[0],])  #326 (line in Coconut source)
        await runEffect((_coconut_op_U3e_U2d_U3e)(each([1, 2, 3]), C.toOutput(box[0])))  #327 (line in Coconut source)
        return pure((refs, box[1]))  #328 (line in Coconut source)


    refs, into = unIO(go())  #330 (line in Coconut source)
    gc.collect()  #331 (line in Coconut source)
    unIO(atomically(unIO(readIORef(refs))[0].send(4)))  #332 (line in Coconut source)
    unIO(writeIORef(refs, []))  #333 (line in Coconut source)
    gc.collect()  #334 (line in Coconut source)
    assert unIO(P.toListM(C.fromInput(into))) == [1, 2, 3, 4]  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sealed_when_unused)  #320 (line in Coconut source)


def test_inputs_and_outputs() -> None:  #338 (line in Coconut source)
    @do  #339 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #340 (line in Coconut source)
    async def go() -> IO[T.Any]:  #340 (line in Coconut source)
        out1, in1 = await C.spawn(C.unbounded)  #341 (line in Coconut source)
        out2, in2 = await C.spawn(C.unbounded)  #342 (line in Coconut source)
        both = (_coconut_op_U3c_U3e)(out1, contramap((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), out2))  #343 (line in Coconut source)
        await runEffect((_coconut_op_U3e_U2d_U3e)(each([1, 2]), C.toOutput(both)))  #344 (line in Coconut source)
        pairs = await atomically((liftA2((_coconut_comma_op), in1, in2)).recv)  #345 (line in Coconut source)
        either_one = await atomically(((_coconut_op_U3c_U3e)(in2, in1)).recv)  #346 (line in Coconut source)
        sent = await atomically(C.Output.__mempty__().send(1))  #347 (line in Coconut source)
        ended = await atomically(C.Input.__mempty__().recv)  #348 (line in Coconut source)
        return pure((pairs, either_one, sent, ended))  #349 (line in Coconut source)


    assert unIO(go()) == (Just((1, 10)), Just(20), False, nothing)  #351 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_inputs_and_outputs)  #338 (line in Coconut source)
