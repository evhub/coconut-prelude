#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcd8ab6be

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_pipes_text.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Pipes.Text, Pipes.ByteString, Pipes.Attoparsec, and Pipes.Extras."""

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



import io  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)
from pathlib import Path  #5 (line in Coconut source)

from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.classes import seqM  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Control.Foldl import sum as sum_of  #10 (line in Coconut source)
from prelude.Control.Lens import over  #11 (line in Coconut source)
from prelude.Control.Lens import view  #11 (line in Coconut source)
import prelude.Data.Attoparsec.Text as A  #12 (line in Coconut source)
import prelude.Data.ByteString as B  #13 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #14 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #15 (line in Coconut source)
from prelude.Data.IORef import newIORef  #15 (line in Coconut source)
from prelude.Data.IORef import readIORef  #15 (line in Coconut source)
import prelude.Pipes.Attoparsec as PA  #16 (line in Coconut source)
import prelude.Pipes.ByteString as PB  #17 (line in Coconut source)
import prelude.Pipes.Extras as X  #18 (line in Coconut source)
import prelude.Pipes.Group as G  #19 (line in Coconut source)
import prelude.Pipes.Parse as PP  #20 (line in Coconut source)
import prelude.Pipes.Prelude as P  #21 (line in Coconut source)
import prelude.Pipes.Prelude.Text as PT  #22 (line in Coconut source)
import prelude.Pipes.Text as Text  #23 (line in Coconut source)
import prelude.Pipes.Text.Encoding as E  #24 (line in Coconut source)
import prelude.Pipes.Text.IO as TIO  #25 (line in Coconut source)
from prelude.Pipes import Producer  #26 (line in Coconut source)
from prelude.Pipes import each  #26 (line in Coconut source)
from prelude.Pipes import runEffect  #26 (line in Coconut source)
from prelude.Pipes import yield_  #26 (line in Coconut source)
from prelude.Pipes import _coconut_op_U3e_U2d_U3e  #26 (line in Coconut source)
from prelude.Pipes.Core import _coconut_op_U2b_U3e_U3e  #27 (line in Coconut source)
from prelude.Pipes.Core import request  #27 (line in Coconut source)
from prelude.Pipes.Safe import runSafeT  #28 (line in Coconut source)
from prelude.tests.helpers import raised  #29 (line in Coconut source)

import pytest  #31 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def _listed(p: Producer[T.Any, T.Any]) -> T.Any:  #34 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(P.toListM_(p))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listed)  #34 (line in Coconut source)


def _pieces(s: T.Any) -> _coconut.typing.Sequence[T.Any]:  #37 (line in Coconut source)
    """s in pieces of several sizes, and with empty ones."""  #38 (line in Coconut source)
    def _coconut_where_cut_0(xs: T.Any, n: int) -> _coconut.typing.Sequence[T.Any]:  #41 (line in Coconut source)
        return [xs[i:i + n] for i in range(0, len(xs), n)]  #45 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_cut_0, None, lambda: {"T": lambda: T, "int": lambda: int, "_coconut": lambda: _coconut})  #44 (line in Coconut source)


    return [  #39 (line in Coconut source)
        each([s,]),  #40 (line in Coconut source)
        *(each(_coconut_where_cut_0(s, n)) for n in (1, 2, 3, 5)),  #41 (line in Coconut source)
        each([s[:0], s[:1], s[:0], s[1:], s[:0]])]  #42 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces)  #37 (line in Coconut source)


def _same(func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #49 (line in Coconut source)
    """What func gives, which has to be the same however s is cut up."""  #50 (line in Coconut source)
    results = [func(p) for p in _pieces(s)]  #51 (line in Coconut source)
    assert results == [results[0],] * len(results)  #52 (line in Coconut source)
    return results[0]  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same)  #49 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def _text(p: Producer[T.Any, T.Any]) -> str:  #56 (line in Coconut source)
    return _coconut_tail_call_of(Text.toLazy)(p)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #56 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def _bytes(p: Producer[T.Any, T.Any]) -> bytes:  #59 (line in Coconut source)
    return _coconut_tail_call_of(PB.toLazy)(p)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bytes)  #59 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _split(l: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #62 (line in Coconut source)
    """What a lens to the beginning splits s into."""  #63 (line in Coconut source)
    join = _text if (_coconut.isinstance)(s, str) else _bytes  #64 (line in Coconut source)

    def both(p: Producer[T.Any, T.Any]) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #66 (line in Coconut source)
        _coconut_where_first_0, _coconut_where_rest_0 = _listed(view(l, p))  #68 (line in Coconut source)

        return (join(each(_coconut_where_first_0)), join(_coconut_where_rest_0))  #67 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"Producer": lambda: Producer, "T": lambda: T, "_coconut": lambda: _coconut})  #66 (line in Coconut source)


    return _coconut_tail_call_of(_same)(both, s)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #62 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _groups(split: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #73 (line in Coconut source)
    """The groups that split makes of s."""  #74 (line in Coconut source)
    return _coconut_tail_call_of(_same)(lambda p: list(P.toList(  #75 (line in Coconut source)
        G.folds(lambda acc, x: acc + x, s[:0], ident, split(p))))  #76 (line in Coconut source)
        , s)  #77 (line in Coconut source)


# Pipes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_groups)  #73 (line in Coconut source)


def test_pipes() -> None:  #83 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def piped(pipe: T.Any, s: T.Any) -> T.Any:  #84 (line in Coconut source)
        return _coconut_tail_call_of(_same)(lambda p: (_text if (_coconut.isinstance)(s, str) else _bytes)((_coconut_op_U3e_U2d_U3e)(p, pipe)), s)  #85 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(piped, None, lambda: {"T": lambda: T})  #84 (line in Coconut source)


    assert piped(Text.map(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper"))), "abc") == "ABC"  #87 (line in Coconut source)
    assert piped(PB.map((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), b"abc") == b"bcd"  #88 (line in Coconut source)
    assert piped(Text.concatMap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))), "abc") == "aabbcc"  #89 (line in Coconut source)
    assert piped(PB.concatMap(lambda x: bytes([x, 0])), b"ab") == b"a\0b\0"  #90 (line in Coconut source)
    assert piped(Text.filter((_coconut_complex_partial(_coconut.operator.ne, {1: "b"}, 2, ()))), "abcb") == "ac"  #91 (line in Coconut source)
    assert piped(PB.filter((_coconut_complex_partial(_coconut.operator.ne, {1: 98}, 2, ()))), b"abcb") == b"ac"  #92 (line in Coconut source)
    assert piped(Text.takeWhile((_coconut_complex_partial(_coconut.operator.ne, {1: "c"}, 2, ()))), "abcab") == "ab"  #93 (line in Coconut source)
    assert piped(PB.takeWhile((_coconut_complex_partial(_coconut.operator.ne, {1: 120}, 2, ()))), b"abc") == b"abc"  #94 (line in Coconut source)
    assert piped(PB.scan(lambda x, y: (x + y) % 256, 0), bytes([1, 2, 3])) == (  #95 (line in Coconut source)
        bytes([0, 1, 3, 6]))  #96 (line in Coconut source)
    assert piped(Text.scan(max, "a"), "abac") == "aabbc"  #98 (line in Coconut source)
    assert piped(Text.toUpper, "abc") == "ABC"  #99 (line in Coconut source)
    assert piped(Text.toLower, "AbC") == "abc"  #100 (line in Coconut source)
    assert piped(Text.stripStart, "   ab c ") == "ab c "  #101 (line in Coconut source)
    # (take ends the pipeline, so nothing else is awaited)
    assert _text((_coconut_op_U3e_U2d_U3e)(each(["ab", "cd", "ef"]), Text.take(3))) == "abc"  #103 (line in Coconut source)
    assert _bytes((_coconut_op_U3e_U2d_U3e)(each([b"ab", b"cd"]), PB.take(0))) == b""  #104 (line in Coconut source)
    assert _same(lambda p: list(P.toList((_coconut_op_U3e_U2d_U3e)(p, PB.elemIndices(97)))), b"abcaba") == [0, 3, 5]  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pipes)  #83 (line in Coconut source)


def test_folds() -> None:  #108 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def fold(func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #109 (line in Coconut source)
        return _coconut_tail_call_of(_same)(lambda p: runIdentity(func(p)), s)  #110 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T})  #109 (line in Coconut source)


    assert fold(Text.length, "abc") == 3  #112 (line in Coconut source)
    assert (fold(Text.head, "abc"), fold(Text.head, "")) == (Just("a"), nothing)  #113 (line in Coconut source)
    assert (fold(Text.last, "abc"), fold(PB.last, b"ab")) == (Just("c"), Just(98))  #114 (line in Coconut source)
    assert (fold(Text.null, "a"), fold(Text.null, "")) == (False, True)  #115 (line in Coconut source)
    assert fold(Text.maximum, "abcb") == Just("c")  #116 (line in Coconut source)
    assert fold(PB.minimum, b"cab") == Just(97)  #117 (line in Coconut source)
    assert fold(PB.minimum, b"") == nothing  #118 (line in Coconut source)
    assert (fold(_coconut_lambda_partial(Text.any, ((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit"))), "ab1"), fold(_coconut_lambda_partial(Text.all, ((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit"))), "ab1")) == (  #119 (line in Coconut source)
        True, False)  #120 (line in Coconut source)
    assert (fold(_coconut_partial(PB.elem, 97), b"cab"), fold(_coconut_partial(PB.notElem, 97), b"cab")) == (True, False)  #122 (line in Coconut source)
    assert (fold(_coconut_partial(Text.find, (_coconut_complex_partial(_coconut.operator.gt, {1: "a"}, 2, ()))), "abc"), fold(_coconut_partial(Text.index, 2), "abc")) == (  #123 (line in Coconut source)
        Just("b"), Just("c"))  #124 (line in Coconut source)
    assert fold(_coconut_partial(Text.index, 3), "abc") == nothing  #126 (line in Coconut source)
    assert (fold(_coconut_partial(PB.count, 97), b"abca"), fold(_coconut_partial(PB.elemIndex, 99), b"abca")) == (  #127 (line in Coconut source)
        2,  #128 (line in Coconut source)
        Just(2))  #129 (line in Coconut source)
    assert fold(_coconut_partial(PB.findIndex, (_coconut_complex_partial(_coconut.operator.gt, {1: 99}, 2, ()))), b"abca") == nothing  #131 (line in Coconut source)
    assert fold(_coconut_lambda_partial(Text.foldChars, lambda n, c: n + int(c), 0, str), "123") == "6"  #132 (line in Coconut source)
    assert runIdentity(PB.toLazyM_((seqM)(each([b"a", b"b"]), pure(3)))) == (b"ab", 3)  #133 (line in Coconut source)


# Lenses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_folds)  #108 (line in Coconut source)


def test_beginnings() -> None:  #139 (line in Coconut source)
    assert _split(Text.splitAt(3), "abcde") == ("abc", "de")  #140 (line in Coconut source)
    assert _split(Text.splitAt(0), "abcde") == ("", "abcde")  #141 (line in Coconut source)
    assert _split(Text.splitAt(9), "abcde") == ("abcde", "")  #142 (line in Coconut source)
    assert _split(Text.span(((lambda _coconut_obj: _coconut_obj.isalpha()) if TYPE_CHECKING else _coconut.operator.methodcaller("isalpha"))), "ab12") == ("ab", "12")  #143 (line in Coconut source)
    assert _split(Text.break_((_coconut_complex_partial(_coconut.operator.eq, {1: "1"}, 2, ()))), "ab12") == ("ab", "12")  #144 (line in Coconut source)
    assert _split(PB.break_((_coconut_complex_partial(_coconut.operator.eq, {1: 120}, 2, ()))), b"ab12") == (b"ab12", b"")  #145 (line in Coconut source)
    assert _split(Text.line, "ab\ncd\n") == ("ab", "\ncd\n")  #146 (line in Coconut source)
    assert _split(PB.line, b"ab\ncd\n") == (b"ab", b"\ncd\n")  #147 (line in Coconut source)
    assert _split(Text.word, "  ab cd") == ("  ab", " cd")  #148 (line in Coconut source)
    assert _split(PB.word, b"ab\tcd") == (b"ab", b"\tcd")  #149 (line in Coconut source)
    assert _split(Text.group, "aabaa") == ("aa", "baa")  #150 (line in Coconut source)
    assert _split(Text.group, "") == ("", "")  #151 (line in Coconut source)
    assert _split(PB.groupBy((_coconut.operator.le)), b"baba") == (b"b", b"aba")  #152 (line in Coconut source)
    assert _split(PB.breakOn(b"xxy"), b"abxxxyz") == (b"abx", b"xxyz")  #153 (line in Coconut source)
    assert _split(Text.breakOn("xy"), "axbx") == ("axbx", "")  #154 (line in Coconut source)
    assert _text(over(Text.splitAt(2), lambda p: (_coconut_op_U3e_U2d_U3e)(p, Text.map(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")))), each(["a", "bc"]))) == (  #155 (line in Coconut source)
        "ABc")  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_beginnings)  #139 (line in Coconut source)


def test_text_changes() -> None:  #160 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def changed(func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #161 (line in Coconut source)
        return _coconut_tail_call_of(_same)(_coconut_base_compose(func, ((_text if (_coconut.isinstance)(s, str) else _bytes), 0, False)), s)  #162 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(changed, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T})  #161 (line in Coconut source)


    assert changed(_coconut_partial(Text.drop, 2), "abc") == "c"  #164 (line in Coconut source)
    assert changed(_coconut_partial(Text.drop, 5), "abc") == ""  #165 (line in Coconut source)
    assert changed(_coconut_lambda_partial(Text.dropWhile, ((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace"))), "  ab ") == "ab "  #166 (line in Coconut source)
    assert changed(_coconut_partial(Text.intersperse, ","), "abc") == "a,b,c"  #167 (line in Coconut source)
    assert changed(_coconut_partial(PB.intersperse, 44), b"abc") == b"a,b,c"  #168 (line in Coconut source)
    assert changed(_coconut_lambda_partial(over, Text.unpack, lambda p: (_coconut_op_U3e_U2d_U3e)(p, P.map(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper"))))), "abc") == "ABC"  #169 (line in Coconut source)
    assert [*P.toList(view(PB.pack, each([97, 98, 99]))),] == [b"abc",]  #170 (line in Coconut source)
    assert [*P.toList(view(Text.unpack, each(["ab", "c"]))),] == ["a", "b", "c"]  #171 (line in Coconut source)
    assert [*P.toList(PB.chunksOf_(2, each([b"abc", b"de"]))),] == [b"ab", b"cd", b"e"]  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text_changes)  #160 (line in Coconut source)


def test_groups() -> None:  #175 (line in Coconut source)
    assert _groups(_coconut_partial(view, Text.chunksOf(2)), "abcde") == ["ab", "cd", "e"]  #176 (line in Coconut source)
    assert _groups(_coconut_partial(view, Text.groups), "aabcc") == ["aa", "b", "cc"]  #177 (line in Coconut source)
    assert _groups(_coconut_lambda_partial(Text.splitsWith, ((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit"))), "a1bc23") == ["a", "bc", "", ""]  #178 (line in Coconut source)
    assert _groups(_coconut_lambda_partial(Text.splitsWith, ((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit"))), "") == []  #179 (line in Coconut source)
    assert _groups(_coconut_partial(view, PB.splits(44)), b",a,") == [b"", b"a", b""]  #180 (line in Coconut source)
    assert _groups(_coconut_partial(view, PB.splitOn(b"--")), b"a--b---c") == [b"a", b"b", b"-c"]  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_groups)  #175 (line in Coconut source)


@pytest.mark.parametrize(  #184 (line in Coconut source)
    "s", ["", "\n", "a", "a\n", "a\nb", "\na\n\nbc\n", "ab cd\n e "])  #185 (line in Coconut source)
@_coconut_lazy_annotated  #187 (line in Coconut source)
def test_lines_and_words(s: str) -> None:  #187 (line in Coconut source)
    """They're as str's own."""  #188 (line in Coconut source)
    assert _groups(_coconut_partial(view, Text.lines), s) == (  #189 (line in Coconut source)
        s.removesuffix("\n").split("\n") if s else [])  #190 (line in Coconut source)
    assert _groups(_coconut_partial(view, Text.words), s) == s.split()  #192 (line in Coconut source)
    bs = s.encode()  #193 (line in Coconut source)
    assert _groups(_coconut_partial(view, PB.lines), bs) == [  #194 (line in Coconut source)
        *map(((lambda _coconut_obj: _coconut_obj.encode()) if TYPE_CHECKING else _coconut.operator.methodcaller("encode")), _groups(_coconut_partial(view, Text.lines), s)),]  #195 (line in Coconut source)
    assert _groups(PB.words, bs) == bs.split()  #197 (line in Coconut source)
    ended = s if not s or s.endswith("\n") else s + "\n"  #198 (line in Coconut source)
    assert _same(_coconut_base_compose(_coconut_partial(over, Text.lines, ident), (_text, 0, False)), s) == ended  #199 (line in Coconut source)
    assert _same(_coconut_base_compose(_coconut_partial(view, Text.words), (_coconut_partial(view, Text.unwords), 0, False), (_text, 0, False)), s) == " ".join(  #200 (line in Coconut source)
        s.split())  #201 (line in Coconut source)
    assert _same(_coconut_base_compose(PB.words, (PB.unwords, 0, False), (_bytes, 0, False)), bs) == b" ".join(bs.split())  #203 (line in Coconut source)



def test_taking_lines() -> None:  #206 (line in Coconut source)
    first_two = _coconut_partial(over, Text.lines, _coconut_partial(G.takes_, 2))  #207 (line in Coconut source)
    assert _same(_coconut_base_compose(first_two, (_text, 0, False)), "one\ntwo\nthree\nfour") == "one\ntwo\n"  #208 (line in Coconut source)
    assert _same(  #209 (line in Coconut source)
        _coconut_base_compose(_coconut_partial(view, Text.lines), (_coconut_partial(Text.intercalate, yield_(", ")), 0, False), (_text, 0, False)), "one\ntwo\n"  #210 (line in Coconut source)
        ) == "one, two"  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_taking_lines)  #206 (line in Coconut source)


def test_drawing() -> None:  #214 (line in Coconut source)
    def drawn(p: Producer[T.Any, T.Any]) -> T.Any:  #215 (line in Coconut source)
        _coconut_where_x_0, _coconut_where_rest_1 = runIdentity(PP.runStateT(parser, p))  #217 (line in Coconut source)

        return (_coconut_where_x_0, _text(_coconut_where_rest_1))  #216 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"Producer": lambda: Producer, "T": lambda: T})  #215 (line in Coconut source)


    parser = (bind)(Text.drawChar, (lambda x: (bind)(Text.peekChar, (lambda y:  #219 (line in Coconut source)
        ((bind)(Text.unDrawChar("z"), (lambda _: Text.isEndOfChars.__fmap__(lambda end: (x, y, end)))))))))  #220 (line in Coconut source)
    assert _same(drawn, "abc") == ((Just("a"), Just("b"), False), "zbc")  #222 (line in Coconut source)
    assert _same(drawn, "") == ((nothing, nothing, False), "z")  #223 (line in Coconut source)


# Encodings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_drawing)  #214 (line in Coconut source)


@pytest.mark.parametrize("codec, name", [  #229 (line in Coconut source)
    (E.utf8, "utf-8"),  #230 (line in Coconut source)
    (E.utf16LE, "utf-16-le"),  #231 (line in Coconut source)
    (E.utf16BE, "utf-16-be"),  #232 (line in Coconut source)
    (E.utf32LE, "utf-32-le"),  #233 (line in Coconut source)
    (E.utf32BE, "utf-32-be")])  #234 (line in Coconut source)
@_coconut_lazy_annotated  #236 (line in Coconut source)
def test_codecs(codec: T.Any, name: str) -> None:  #236 (line in Coconut source)
    s = "añ€😀b"  #237 (line in Coconut source)

    def decoded(p: Producer[T.Any, T.Any]) -> T.Any:  #239 (line in Coconut source)
        _coconut_where_text_0, _coconut_where_rest_2 = _listed(E.decode(codec, p))  #241 (line in Coconut source)

        return ("".join(_coconut_where_text_0), _bytes(_coconut_where_rest_2))  #240 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decoded, None, lambda: {"Producer": lambda: Producer, "T": lambda: T})  #239 (line in Coconut source)


    assert _same(decoded, s.encode(name)) == (s, b"")  #243 (line in Coconut source)
    assert _same(  #244 (line in Coconut source)
        _coconut_base_compose(_coconut_lambda_partial(over, codec, lambda p: (_coconut_op_U3e_U2d_U3e)(p, Text.toUpper)), (_bytes, 0, False)), s.encode(name)  #245 (line in Coconut source)
        ) == s.upper().encode(name)  #246 (line in Coconut source)



def test_invalid_bytes() -> None:  #249 (line in Coconut source)
    def decoded(p: Producer[T.Any, T.Any]) -> T.Any:  #250 (line in Coconut source)
        _coconut_where_text_1, _coconut_where_rest_3 = _listed(E.decodeUtf8(p))  #252 (line in Coconut source)

        return ("".join(_coconut_where_text_1), _bytes(_coconut_where_rest_3))  #251 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decoded, None, lambda: {"Producer": lambda: Producer, "T": lambda: T})  #250 (line in Coconut source)


    assert _same(decoded, b"a\xc3\xb1\xffbc") == ("añ", b"\xffbc")  #254 (line in Coconut source)
    # (the start of a character at the end)
    assert _same(decoded, b"ab\xe2\x82") == ("ab", b"\xe2\x82")  #256 (line in Coconut source)

    @_coconut_tco  #258 (line in Coconut source)
    def ended(p: Producer[T.Any, T.Any]) -> T.Any:  #258 (line in Coconut source)
        _coconut_where___0, _coconut_where_end_0 = _listed(view(E.eof, view(E.utf8, p)))  #260 (line in Coconut source)

        if (isinstance)(_coconut_where_end_0, Left):  #259 (line in Coconut source)
            return _coconut_tail_call_of(_bytes)(_coconut_where_end_0.x)  #259 (line in Coconut source)
        return _coconut_where_end_0  #259 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ended, None, lambda: {"Producer": lambda: Producer, "T": lambda: T})  #258 (line in Coconut source)


    assert _same(ended, b"ab\xff") == b"\xff"  #262 (line in Coconut source)
    assert _same(ended, b"ab") == Right(())  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_invalid_bytes)  #249 (line in Coconut source)


def test_ascii() -> None:  #266 (line in Coconut source)
    def both(convert: _coconut.typing.Callable[[T.Any], T.Any], join: T.Any, p: T.Any) -> T.Any:  #267 (line in Coconut source)
        _coconut_where_out_0, _coconut_where_rest_4 = _listed(convert(p))  #269 (line in Coconut source)

        return (join(each(_coconut_where_out_0)), (_text if join is _bytes else _bytes)(_coconut_where_rest_4))  #268 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T})  #267 (line in Coconut source)


    assert _same(_coconut_partial(both, E.encodeAscii, _bytes), "abñc") == (b"ab", "ñc")  #271 (line in Coconut source)
    assert _same(_coconut_partial(both, E.decodeAscii, _text), b"ab\xffc") == ("ab", b"\xffc")  #272 (line in Coconut source)
    assert _same(_coconut_partial(both, E.encodeIso8859_1, _bytes), "abñ€c") == (b"ab\xf1", "€c")  #273 (line in Coconut source)
    assert _same(_coconut_partial(both, E.decodeIso8859_1, _text), b"ab\xf1") == ("abñ", b"")  #274 (line in Coconut source)


# Input and output:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ascii)  #266 (line in Coconut source)


def test_handles() -> None:  #280 (line in Coconut source)
    data = bytes(range(256)) * 300  #281 (line in Coconut source)
    source, sink = io.BytesIO(data), io.BytesIO()  #282 (line in Coconut source)
    unIO(runEffect((_coconut_op_U3e_U2d_U3e)(PB.fromHandle(source), PB.toHandle(sink))))  #283 (line in Coconut source)
    assert sink.getvalue() == data  #284 (line in Coconut source)
    sizes = P.toListM((_coconut_op_U3e_U2d_U3e)(PB.hGet(50000, io.BytesIO(data)), P.map(len)))  #285 (line in Coconut source)
    assert unIO(sizes) == [50000, 26800]  #286 (line in Coconut source)
    part = (_coconut_op_U3e_U2d_U3e)(PB.hGetRange(70000, 10, io.BytesIO(data)), PB.take(20))  #287 (line in Coconut source)
    assert unIO(PB.toLazyM(part)) == data[70000:70020]  #288 (line in Coconut source)
    assert unIO(runEffect((_coconut_op_U2b_U3e_U3e)(_coconut_partial(PB.hGetN, io.BytesIO(data)),  #289 (line in Coconut source)
        ((bind)(request(2), (lambda x: request(3).__fmap__(_coconut_partial((_coconut_comma_op), x)))))  #290 (line in Coconut source)
        ))) == (data[:2], data[2:5])  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_handles)  #280 (line in Coconut source)


def test_files(tmp_path: Path) -> None:  #294 (line in Coconut source)
    path, copy = str(tmp_path / "a"), str(tmp_path / "b")  #295 (line in Coconut source)
    words = ["one", "two\n", "", "three\nfour"]  #296 (line in Coconut source)
    unIO(runSafeT(runEffect((_coconut_op_U3e_U2d_U3e)(each(words), TIO.writeFile(path)))))  #297 (line in Coconut source)
    assert unIO(runSafeT(Text.toLazyM(TIO.readFile(path)))) == "".join(words)  #298 (line in Coconut source)
    unIO(runSafeT(runEffect((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(  #299 (line in Coconut source)
        PT.readFileLn(path), P.map(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")))), PT.writeFileLn(copy)))))  #300 (line in Coconut source)
    assert unIO(B.readFile(copy)).split() == [b"ONETWO", b"THREE", b"FOUR"]  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #294 (line in Coconut source)


def test_stdout_closed() -> None:  #305 (line in Coconut source)
    """Writing ends when nothing reads it any more, and not because of other errors."""  #306 (line in Coconut source)
    from prelude.base.chunks import while_read  #307 (line in Coconut source)

    @_coconut_tco  #309 (line in Coconut source)
    def failing(err: Exception) -> T.Any:  #309 (line in Coconut source)
        return _coconut_tail_call_of(while_read)(lambda _: IO(lambda: raise_(err)))  #309 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(failing, None, lambda: {"Exception": lambda: Exception, "T": lambda: T})  #309 (line in Coconut source)


    def raise_(err: Exception) -> T.Any:  #311 (line in Coconut source)
        raise err  #312 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(raise_, None, lambda: {"Exception": lambda: Exception, "T": lambda: T})  #311 (line in Coconut source)


    assert unIO(runEffect((_coconut_op_U3e_U2d_U3e)(each("abc"), failing(BrokenPipeError())))) == ()  #314 (line in Coconut source)
    assert (_coconut.isinstance)(raised(  #315 (line in Coconut source)
        lambda: unIO(runEffect((_coconut_op_U3e_U2d_U3e)(each("abc"), failing(FileNotFoundError()))))),  #316 (line in Coconut source)
        FileNotFoundError)  #317 (line in Coconut source)


# Pipes.Attoparsec:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stdout_closed)  #305 (line in Coconut source)


_four: A.Parser[str] = A.anyChar.__bind__(  #323 (line in Coconut source)
    lambda c: A.string(c * 3).__fmap__(const(c)))  #324 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #323 (line in Coconut source)


@pytest.mark.parametrize("ok, pieces, found, rest", [  #328 (line in Coconut source)
    (True, [], "", []),  #329 (line in Coconut source)
    (True, ["",], "", []),  #330 (line in Coconut source)
    (True, ["aaaaaaaa",], "aa", []),  #331 (line in Coconut source)
    (True, ["aaaa", "", "bbbb"], "ab", []),  #332 (line in Coconut source)
    (False, ["aaaab",], "a", ["b",]),  #333 (line in Coconut source)
    (False, ["aaxbb",], "", ["aaxbb",]),  #334 (line in Coconut source)
    (False, ["aaaavz",], "a", ["vz",]),  #335 (line in Coconut source)
    (True, ["", "aaaa"], "a", []),  #336 (line in Coconut source)
    (True, ["a", "aaa"], "a", []),  #337 (line in Coconut source)
    (False, ["abcd", "efgh"], "", ["abcd", "efgh"]),  #338 (line in Coconut source)
    (False, ["a", "axbb"], "", ["a", "axbb"]),  #339 (line in Coconut source)
    (False, ["aaaab", "bxz"], "a", ["b", "bxz"]),  #340 (line in Coconut source)
    (True, ["a", "a", "aa"], "a", []),  #341 (line in Coconut source)
    (False, ["a", "a", "axbb"], "", ["a", "a", "axbb"])])  #342 (line in Coconut source)
@_coconut_lazy_annotated  #344 (line in Coconut source)
def test_parsed(ok: bool, pieces: T.Any, found: str, rest: T.Any) -> None:  #344 (line in Coconut source)
    """These are pipes-attoparsec's own tests."""  #345 (line in Coconut source)
    xs, end = _listed(PA.parsed(_four, each(pieces)))  #346 (line in Coconut source)
    assert ("".join(xs), (isinstance)(end, Right)) == (found, ok)  #347 (line in Coconut source)
    assert rest == ([] if ok else list(P.toList(end.x[1])))  #348 (line in Coconut source)



def test_parse_lengths() -> None:  #351 (line in Coconut source)
    number = A.decimal.__bind__(lambda n: A.skipSpace.__fmap__(const(n)))  #352 (line in Coconut source)
    xs, _ = _listed(PA.parsedL(number, each(["1", "2 3", "45 ", "6"])))  #353 (line in Coconut source)
    assert list(xs) == [(3, 12), (4, 345), (1, 6)]  #354 (line in Coconut source)
    parser = (bind)(PA.parse(number), (lambda x: PA.isEndOfParserInput.__fmap__(_coconut_partial((_coconut_comma_op), x))))  #355 (line in Coconut source)
    assert runIdentity(PP.evalStateT(parser, each(["1", "2 3"]))) == (  #356 (line in Coconut source)
        Just(Right(12)),  #357 (line in Coconut source)
        False)  #358 (line in Coconut source)
    assert runIdentity(PP.evalStateT(parser, each(["12",]))) == (Just(Right(12)), True)  #360 (line in Coconut source)
    assert runIdentity(PP.evalStateT(parser, each(["",]))) == (nothing, True)  #361 (line in Coconut source)
    failed, _end = runIdentity(PP.evalStateT(parser, each(["x",])))  #362 (line in Coconut source)
    assert (isinstance)(failed.x.x, PA.ParsingError)  #363 (line in Coconut source)


# Pipes.Extras:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse_lengths)  #351 (line in Coconut source)


def test_sides() -> None:  #369 (line in Coconut source)
    mixed = each([Left(1), Right("a"), Left(2), Right("b")])  #370 (line in Coconut source)
    assert [*P.toList((_coconut_op_U3e_U2d_U3e)(mixed, X.left(P.map((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())))))),] == [  #371 (line in Coconut source)
        Left(10), Right("a"), Left(20), Right("b")]  #372 (line in Coconut source)
    assert [*P.toList((_coconut_op_U3e_U2d_U3e)(mixed, X.splitPipes(P.drop(1), P.map(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")))))),] == [  #374 (line in Coconut source)
        Right("A"), Left(2), Right("B")]  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sides)  #369 (line in Coconut source)


def test_scans_of_folds() -> None:  #379 (line in Coconut source)
    numbers = each([1, 2, 3])  #380 (line in Coconut source)
    assert runIdentity(X.fold(sum_of, numbers)) == 6  #381 (line in Coconut source)
    assert [*P.toList((_coconut_op_U3e_U2d_U3e)(numbers, X.scan(sum_of))),] == [0, 1, 3, 6]  #382 (line in Coconut source)
    assert [*P.toList((_coconut_op_U3e_U2d_U3e)(numbers, X.scan1i((_coconut.operator.add)))),] == [1, 3, 6]  #383 (line in Coconut source)
    assert [*P.toList((_coconut_op_U3e_U2d_U3e)(numbers, X.scan1iM(lambda x, y: pure(x * y)))),] == [1, 2, 6]  #384 (line in Coconut source)
    assert [*P.toList((_coconut_op_U3e_U2d_U3e)(numbers, over(X.input, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), P.map((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))))),] == [4, 6, 8]  #385 (line in Coconut source)
    assert [*P.toList(over(X.output, str, numbers)),] == ["1", "2", "3"]  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scans_of_folds)  #379 (line in Coconut source)


def test_from_proxy() -> None:  #389 (line in Coconut source)
    @_coconut_tco  #390 (line in Coconut source)
    def steps() -> T.Any:  #390 (line in Coconut source)
        return _coconut_tail_call_of(X.fromProxy)(  #391 (line in Coconut source)
            X.toProxy(  #392 (line in Coconut source)
                lambda ask, tell: ask(  #393 (line in Coconut source)
                    "a", lambda x: tell(x + 1, lambda y: pure(x * y)))),  #394 (line in Coconut source)
            lambda q, go_on: (bind)(note(q), (lambda _: go_on(5))),  #397 (line in Coconut source)
            lambda x, go_on: (bind)(note(x), (lambda _: go_on(7))))  #398 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(steps, None, lambda: {"T": lambda: T})  #390 (line in Coconut source)


    log = unIO(newIORef([]))  #401 (line in Coconut source)
    note = lambda x: modifyIORef(log, lambda xs: [*xs, x])  #402 (line in Coconut source)
    assert unIO(steps()) == 35  #403 (line in Coconut source)
    assert unIO(readIORef(log)) == ["a", 6]  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_from_proxy)  #389 (line in Coconut source)


def test_progress(capsys: T.Any) -> None:  #407 (line in Coconut source)
    unIO(runEffect((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(each("ab"), X.progress), P.drain)))  #408 (line in Coconut source)
    assert capsys.readouterr().out == "| 0\b\b\b/ 1\b\b\b- 2"  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_progress)  #407 (line in Coconut source)


def test_long_text() -> None:  #412 (line in Coconut source)
    n = 20000  #413 (line in Coconut source)
    total = Text.length(over(Text.lines, ident, each(["a\n",] * n)))  #414 (line in Coconut source)
    assert runIdentity(total) == 2 * n  #415 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_text)  #412 (line in Coconut source)
