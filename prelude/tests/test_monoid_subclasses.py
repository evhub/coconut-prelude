#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe382e5cf

# Compiled with Coconut version 3.4.0-post_dev127
# This file was compiled from ../../prelude-source/tests/test_monoid_subclasses.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the monoid-subclasses package: its laws, on many values of each type, and examples."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev127', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
from fractions import Fraction  #4 (line in Coconut source)
from itertools import product as _product  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import mconcat  #9 (line in Coconut source)
from prelude.base.classes import mempty  #9 (line in Coconut source)
from prelude.base.classes import asTypeOf  #9 (line in Coconut source)
from prelude.base.show import show  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Monad.State import State  #12 (line in Coconut source)
from prelude.Control.Monad.State import execState  #12 (line in Coconut source)
from prelude.Control.Monad.State import modify  #12 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #13 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #14 (line in Coconut source)
from prelude.Data.Int import Int8  #15 (line in Coconut source)
from prelude.Data.Map.Monoidal import MonoidalMap  #16 (line in Coconut source)
from prelude.Data.Monoid import All  #17 (line in Coconut source)
from prelude.Data.Monoid import Any  #17 (line in Coconut source)
from prelude.Data.Monoid import Dual  #17 (line in Coconut source)
from prelude.Data.Monoid import First  #17 (line in Coconut source)
from prelude.Data.Monoid import Max  #17 (line in Coconut source)
from prelude.Data.Monoid import Min  #17 (line in Coconut source)
from prelude.Data.Monoid import Product  #17 (line in Coconut source)
from prelude.Data.Monoid import Sum  #17 (line in Coconut source)
from prelude.Data.Monoid import Factorial as F  #18 (line in Coconut source)
from prelude.Data.Monoid import Textual as X  #19 (line in Coconut source)
from prelude.Data.Monoid.GCD import commonPrefix  #20 (line in Coconut source)
from prelude.Data.Monoid.GCD import commonSuffix  #20 (line in Coconut source)
from prelude.Data.Monoid.GCD import gcd  #20 (line in Coconut source)
from prelude.Data.Monoid.GCD import stripCommonPrefix  #20 (line in Coconut source)
from prelude.Data.Monoid.GCD import stripCommonSuffix  #20 (line in Coconut source)
from prelude.Data.Monoid.Instances.ByteString.UTF8 import ByteStringUTF8  #27 (line in Coconut source)
from prelude.Data.Monoid.Instances.ByteString.UTF8 import decode  #27 (line in Coconut source)
from prelude.Data.Monoid.Instances.Positioned import LinePositioned  #28 (line in Coconut source)
from prelude.Data.Monoid.Instances.Positioned import OffsetPositioned  #28 (line in Coconut source)
from prelude.Data.Monoid.Instances.Positioned import column  #28 (line in Coconut source)
from prelude.Data.Monoid.Instances.Positioned import extract  #28 (line in Coconut source)
from prelude.Data.Monoid.Instances.Positioned import line  #28 (line in Coconut source)
from prelude.Data.Monoid.Instances.Positioned import position  #28 (line in Coconut source)
from prelude.Data.Monoid.LCM import lcm  #36 (line in Coconut source)
from prelude.Data.Monoid.Monus import monus  #37 (line in Coconut source)
from prelude.Data.Monoid.Monus import overlap  #37 (line in Coconut source)
from prelude.Data.Monoid.Monus import stripOverlap  #37 (line in Coconut source)
from prelude.Data.Monoid.Monus import stripPrefixOverlap  #37 (line in Coconut source)
from prelude.Data.Monoid.Monus import stripSuffixOverlap  #37 (line in Coconut source)
from prelude.Data.Monoid.Null import null  #44 (line in Coconut source)
from prelude.Data.Ord import Down  #45 (line in Coconut source)
from prelude.Data.Semigroup.Cancellative import _coconut_op_U3c_U2f_U3e  #46 (line in Coconut source)
from prelude.Data.Semigroup.Cancellative import cancelAddition  #47 (line in Coconut source)
from prelude.Data.Semigroup.Cancellative import isPrefixOf  #47 (line in Coconut source)
from prelude.Data.Semigroup.Cancellative import isSuffixOf  #47 (line in Coconut source)
from prelude.Data.Semigroup.Cancellative import stripPrefix  #47 (line in Coconut source)
from prelude.Data.Semigroup.Cancellative import stripSuffix  #47 (line in Coconut source)
from prelude.Data.Sequence import Seq  #54 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #55 (line in Coconut source)
from prelude.tests.helpers import raised  #56 (line in Coconut source)


# Values of each type:

_STRS: _coconut.typing.Sequence[T.Any] = ["", "a", "b", "ab", "ba", "aa", "aba", "bab", "aab"]  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
_LISTS = [list(_coconut.map(ord, s)) for s in _STRS]  #62 (line in Coconut source)
_NATS = [Natural(n) for n in (0, 1, 2, 3, 4, 6, 12)]  #63 (line in Coconut source)
_SETS = [frozenset(xs) for xs in ([], [1,], [2,], [1, 2], [2, 3], [1, 2, 3])]  #64 (line in Coconut source)
_MAPS = [  #65 (line in Coconut source)
    frozendict(m)  #66 (line in Coconut source)
    for m in ({}, {1: "a"}, {1: "b"}, {2: "a"}, {1: "a", 2: "b"}, {1: "b", 3: "c"})]  #67 (line in Coconut source)
_UTF8 = [  #69 (line in Coconut source)
    ByteStringUTF8(b)  #70 (line in Coconut source)
    for b in (  #71 (line in Coconut source)
        b"",  #72 (line in Coconut source)
        b"a",  #73 (line in Coconut source)
        "é".encode(),  #74 (line in Coconut source)
        "aé".encode(),  #75 (line in Coconut source)
        b"\xff",  #76 (line in Coconut source)
        b"\xffa",  #77 (line in Coconut source)
        b"\x80",  #78 (line in Coconut source)
        b"a\xc3",  #79 (line in Coconut source)
        "日a".encode())]  #80 (line in Coconut source)

_SEQUENCES: T.Any = {  #84 (line in Coconut source)
    "str": _STRS,  #85 (line in Coconut source)
    "bytes": [s.encode() for s in _STRS],  #86 (line in Coconut source)
    "list": _LISTS,  #87 (line in Coconut source)
    "Seq": [Seq(*xs) for xs in _LISTS],  #88 (line in Coconut source)
    "Dual str": list(map(Dual, _STRS)),  #89 (line in Coconut source)
    "Identity str": list(map(Identity, _STRS))}  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)
_POSITIONED: T.Any = {  #92 (line in Coconut source)
    "OffsetPositioned": [OffsetPositioned(i, s) for i, s in enumerate(_STRS)],  #93 (line in Coconut source)
    "LinePositioned": [LinePositioned.__pure__(s) for s in _STRS]}  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)
_COMMUTATIVE: T.Any = {  #96 (line in Coconut source)
    "unit": [(),],  #97 (line in Coconut source)
    "Sum": list(map(Sum, _NATS)),  #98 (line in Coconut source)
    "Product": list(map(Product, _NATS)),  #99 (line in Coconut source)
    "Const Sum": [Const(Sum(n)) for n in _NATS],  #100 (line in Coconut source)
    "Dual Sum": [Dual(Sum(n)) for n in _NATS],  #101 (line in Coconut source)
    "set": _SETS,  #102 (line in Coconut source)
    "pair of Sum and set": [(Sum(n), s) for n, s in zip(_NATS, _SETS)]}  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)
_MAYBES: T.Any = {"Maybe str": [nothing, *map(Just, _STRS)]}  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)
_PAIRS: T.Any = {"pair of str and list": list(_product(_STRS[:5], _LISTS[:4]))}  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)
_INTS: T.Any = {"Sum int": [Sum(n) for n in (0, 1, -1, 3, -4)]}  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)
_BOOLS: T.Any = {  #108 (line in Coconut source)
    "Any": [Any(False), Any(True)],  #109 (line in Coconut source)
    "All": [All(False), All(True)],  #110 (line in Coconut source)
    "Max": [Max(n) for n in (1, 2, 3)],  #111 (line in Coconut source)
    "Min": [Min(n) for n in (1, 2, 3)]}  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)

_FACTORIAL = {  #115 (line in Coconut source)
    **_SEQUENCES, **_POSITIONED, **_COMMUTATIVE, **_MAYBES, **_PAIRS, **_INTS,  #116 (line in Coconut source)
    "Product int": [Product(n) for n in (0, 1, -1, 12, -6)],  #117 (line in Coconut source)
    "map": _MAPS,  #118 (line in Coconut source)
    "ByteStringUTF8": _UTF8}  #119 (line in Coconut source)
_LEFT = {  #121 (line in Coconut source)
    **_SEQUENCES,  #122 (line in Coconut source)
    **_POSITIONED,  #123 (line in Coconut source)
    **_COMMUTATIVE,  #124 (line in Coconut source)
    **_MAYBES,  #125 (line in Coconut source)
    **_PAIRS,  #126 (line in Coconut source)
    "map": _MAPS,  #127 (line in Coconut source)
    "ByteStringUTF8": _UTF8}  #128 (line in Coconut source)
_RIGHT = {**_SEQUENCES, **_POSITIONED, **_COMMUTATIVE, **_MAYBES, **_PAIRS}  #130 (line in Coconut source)
_OVERLAPPING = {**_SEQUENCES, **_COMMUTATIVE, **_MAYBES, **_PAIRS, "map": _MAPS}  #131 (line in Coconut source)
_TEXTUAL: T.Any = {  #132 (line in Coconut source)
    "str": ["", "a", "1", "a1b", "ab2", "1a"],  #133 (line in Coconut source)
    "list": [[], ["a",], [1,], ["a", 1, "b", "2"], [2, "1", "c"]],  #134 (line in Coconut source)
    "Seq": [Seq(), Seq("a", 1, "b"), Seq(1)],  #135 (line in Coconut source)
    "ByteStringUTF8": _UTF8,  #136 (line in Coconut source)
    **_POSITIONED}  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def _types(samples: T.Dict[str, T.Any]) -> T.Any:  #141 (line in Coconut source)
    return _coconut_tail_call_of(pytest.mark.parametrize)("xs", list(samples.values()), ids=list(samples))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_types)  #141 (line in Coconut source)


def _same(actual: T.Any, expected: T.Any) -> bool:  #145 (line in Coconut source)
    """Whether two values are equal and of the same type."""  #146 (line in Coconut source)
    return actual == expected and type(actual) is type(expected)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same)  #145 (line in Coconut source)


def _failing(law: _coconut.typing.Callable[..., bool], *samples: T.Any) -> _coconut.typing.Sequence[T.Any]:  #150 (line in Coconut source)
    """The values that a law isn't true of."""  #151 (line in Coconut source)
    return [args for args in _product(*samples) if not law(*args)]  #152 (line in Coconut source)


# The laws:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failing)  #150 (line in Coconut source)


@_types({**_FACTORIAL, "First": [First(nothing), First(Just(1))], "Any": _BOOLS["Any"]})  #158 (line in Coconut source)
@_coconut_lazy_annotated  #159 (line in Coconut source)
def test_null(xs: T.Any) -> None:  #159 (line in Coconut source)
    assert _failing(lambda x: null(x) == (x == (asTypeOf)(mempty, x)), xs) == []  #160 (line in Coconut source)
    assert null(mempty) and null(None)  #161 (line in Coconut source)



@_types(_FACTORIAL)  #164 (line in Coconut source)
@_coconut_lazy_annotated  #165 (line in Coconut source)
def test_factors(xs: T.Any) -> None:  #165 (line in Coconut source)
    assert _failing(lambda x: _same((asTypeOf)(mconcat(F.factors(x)), x), x), xs) == []  #166 (line in Coconut source)
    assert _failing(lambda x: all((F.factors(f) == [f,] for f in F.factors(x))), xs) == []  #167 (line in Coconut source)
    assert _failing(lambda x: all((type(f) is type(x) for f in F.factors(x))), xs) == []  #168 (line in Coconut source)
    assert _failing(lambda x: F.length(x) == len(F.factors(x)), xs) == []  #169 (line in Coconut source)
    assert (  #170 (line in Coconut source)
        _failing(lambda x: _same(F.reverse(x), (asTypeOf)(mconcat(F.factors(x)[::-1]), x)), xs)  #171 (line in Coconut source)
        == [])  #172 (line in Coconut source)
    assert _failing(lambda x: F.foldl(lambda l, f: [*l, f], [], x) == F.factors(x), xs) == []  #174 (line in Coconut source)
    assert _failing(lambda x: F.foldr(lambda f, l: [f, *l], [], x) == F.factors(x), xs) == []  #175 (line in Coconut source)
    assert _failing(lambda x: (asTypeOf)(F.foldMap(lambda f: [f,], x), []) == F.factors(x), xs) == []  #176 (line in Coconut source)



@_types(_FACTORIAL)  #179 (line in Coconut source)
@_coconut_lazy_annotated  #180 (line in Coconut source)
def test_splitting_factors(xs: T.Any) -> None:  #180 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    def joined(like: T.Any, parts: T.Any) -> T.Any:  #181 (line in Coconut source)
        return _coconut_tail_call_of((asTypeOf))(mconcat(parts), like)  #181 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(joined, None, lambda: {"T": lambda: T})  #181 (line in Coconut source)


    def splits(x: T.Any, i: int) -> bool:  #183 (line in Coconut source)
        return F.splitAt(i, x) == (F.take(i, x), F.drop(i, x)) == (  #184 (line in Coconut source)
            joined(x, F.factors(x)[:max(i, 0)]), joined(x, F.factors(x)[max(i, 0):]))  #185 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(splits, None, lambda: {"T": lambda: T, "int": lambda: int, "bool": lambda: bool})  #183 (line in Coconut source)


    def prefixes(x: T.Any) -> bool:  #188 (line in Coconut source)
        _coconut_case_match_to_0 = F.splitPrimePrefix(x)  #188 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #189 (line in Coconut source)
        if TYPE_CHECKING:  #189 (line in Coconut source)
            _coconut_match_set_name_first = _coconut_sentinel  #189 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #189 (line in Coconut source)
            first = _coconut_sentinel  #189 (line in Coconut source)
            rest = _coconut_sentinel  #189 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #189 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #189 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #189 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #189 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #189 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_1[0]  #189 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #189 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #189 (line in Coconut source)
        if _coconut_case_match_check_0:  #189 (line in Coconut source)
            first = _coconut_match_set_name_first  #189 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #189 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #189 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((first, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #189 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #189 (line in Coconut source)
            return (first == F.factors(x)[0] == F.primePrefix(x) and mappend(first, rest) == x)  #190 (line in Coconut source)
        return F.factors(x) == [] and F.primePrefix(x) == x  #192 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefixes, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #188 (line in Coconut source)


    def suffixes(x: T.Any) -> bool:  #194 (line in Coconut source)
        _coconut_case_match_to_1 = F.splitPrimeSuffix(x)  #194 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #195 (line in Coconut source)
        if TYPE_CHECKING:  #195 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #195 (line in Coconut source)
            _coconut_match_set_name_last = _coconut_sentinel  #195 (line in Coconut source)
            rest = _coconut_sentinel  #195 (line in Coconut source)
            last = _coconut_sentinel  #195 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #195 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #195 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_temp_2[0]  #195 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #195 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_3[0]  #195 (line in Coconut source)
                    _coconut_match_set_name_last = _coconut_match_temp_3[1]  #195 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #195 (line in Coconut source)
        if _coconut_case_match_check_1:  #195 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #195 (line in Coconut source)
            last = _coconut_match_set_name_last  #195 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #195 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((rest, last))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #195 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #195 (line in Coconut source)
            return (last == F.factors(x)[-1] == F.primeSuffix(x) and mappend(rest, last) == x)  #196 (line in Coconut source)
        return F.factors(x) == [] and F.primeSuffix(x) == x  #198 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(suffixes, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #194 (line in Coconut source)


    def split_by(x: T.Any, prime: T.Any) -> bool:  #200 (line in Coconut source)
        parts = F.split((_coconut_complex_partial(_coconut.operator.eq, {1: prime}, 2, ())), x)  #201 (line in Coconut source)
        with_prime = [  #202 (line in Coconut source)
            p for i, part in enumerate(parts) for p in ([prime, part] if i else [part,])]  #203 (line in Coconut source)
        return (  #205 (line in Coconut source)
            all((prime not in F.factors(part) for part in parts))  #206 (line in Coconut source)
            and joined(x, with_prime) == x)  #207 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(split_by, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #200 (line in Coconut source)


    assert _failing(splits, xs, range(-1, 5)) == []  #210 (line in Coconut source)
    assert _failing(prefixes, xs) == []  #211 (line in Coconut source)
    assert _failing(suffixes, xs) == []  #212 (line in Coconut source)
    assert _failing(  #213 (line in Coconut source)
        lambda x: F.inits(x) == [F.take(i, x) for i in range(F.length(x) + 1)], xs  #214 (line in Coconut source)
        ) == []  #215 (line in Coconut source)
    assert _failing(  #216 (line in Coconut source)
        lambda x: F.tails(x) == [F.drop(i, x) for i in range(F.length(x) + 1)], xs  #217 (line in Coconut source)
        ) == []  #218 (line in Coconut source)
    primes = [f for x in xs for f in F.factors(x)][:6]  #219 (line in Coconut source)
    assert _failing(split_by, xs, primes) == []  #220 (line in Coconut source)
    assert _failing(  #221 (line in Coconut source)
        lambda x, f: F.span((_coconut_complex_partial(_coconut.operator.eq, {1: f}, 2, ())), x) == F.break_((_coconut_complex_partial(_coconut.operator.ne, {1: f}, 2, ())), x) == (  #222 (line in Coconut source)
            F.takeWhile((_coconut_complex_partial(_coconut.operator.eq, {1: f}, 2, ())), x), F.dropWhile((_coconut_complex_partial(_coconut.operator.eq, {1: f}, 2, ())), x)),  #223 (line in Coconut source)
        xs,  #225 (line in Coconut source)
        primes  #226 (line in Coconut source)
        ) == []  #227 (line in Coconut source)
    up_to_2 = lambda n, _: Just(n + 1) if n < 2 else nothing  #228 (line in Coconut source)
    assert _failing(  #229 (line in Coconut source)
        lambda x: F.spanMaybe(0, up_to_2, x) == (*F.splitAt(2, x), min(2, F.length(x))), xs  #230 (line in Coconut source)
        ) == []  #231 (line in Coconut source)



@_types(_LEFT)  #234 (line in Coconut source)
@_coconut_lazy_annotated  #235 (line in Coconut source)
def test_left_reductive(xs: T.Any) -> None:  #235 (line in Coconut source)
    def strips(a: T.Any, b: T.Any) -> bool:  #236 (line in Coconut source)
        _coconut_case_match_to_2 = stripPrefix(a, b)  #236 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #237 (line in Coconut source)
        if TYPE_CHECKING:  #237 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #237 (line in Coconut source)
            rest = _coconut_sentinel  #237 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just):  #237 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #237 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #237 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_4[0]  #237 (line in Coconut source)
                _coconut_case_match_check_2 = True  #237 (line in Coconut source)
        if _coconut_case_match_check_2:  #237 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #237 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #237 (line in Coconut source)
            return isPrefixOf(a, b) and mappend(a, rest) == b  #237 (line in Coconut source)
        return not isPrefixOf(a, b) and all((mappend(a, x) != b for x in xs))  #238 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(strips, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #236 (line in Coconut source)


    def common(a: T.Any, b: T.Any) -> bool:  #240 (line in Coconut source)
        prefix, rest_a, rest_b = stripCommonPrefix(a, b)  #241 (line in Coconut source)
        return (  #242 (line in Coconut source)
            prefix == commonPrefix(a, b) == commonPrefix(b, a)  #243 (line in Coconut source)
            and mappend(prefix, rest_a) == a  #244 (line in Coconut source)
            and mappend(prefix, rest_b) == b  #245 (line in Coconut source)
            and all(  #246 (line in Coconut source)
                (isPrefixOf(x, prefix)  #247 (line in Coconut source)
                for x in xs  #248 (line in Coconut source)
                if isPrefixOf(x, a) and isPrefixOf(x, b))))  #249 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(common, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #240 (line in Coconut source)


    assert _failing(strips, xs, xs) == []  #253 (line in Coconut source)
    assert _failing(lambda a, b: isPrefixOf(a, mappend(a, b)), xs, xs) == []  #254 (line in Coconut source)
    assert _failing(common, xs, xs) == []  #255 (line in Coconut source)



@_types(_RIGHT)  #258 (line in Coconut source)
@_coconut_lazy_annotated  #259 (line in Coconut source)
def test_right_reductive(xs: T.Any) -> None:  #259 (line in Coconut source)
    def strips(a: T.Any, b: T.Any) -> bool:  #260 (line in Coconut source)
        _coconut_case_match_to_3 = stripSuffix(a, b)  #260 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #261 (line in Coconut source)
        if TYPE_CHECKING:  #261 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #261 (line in Coconut source)
            rest = _coconut_sentinel  #261 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Just):  #261 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #261 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #261 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_5[0]  #261 (line in Coconut source)
                _coconut_case_match_check_3 = True  #261 (line in Coconut source)
        if _coconut_case_match_check_3:  #261 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #261 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #261 (line in Coconut source)
            return isSuffixOf(a, b) and mappend(rest, a) == b  #261 (line in Coconut source)
        return not isSuffixOf(a, b) and all((mappend(x, a) != b for x in xs))  #262 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(strips, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #260 (line in Coconut source)


    def common(a: T.Any, b: T.Any) -> bool:  #264 (line in Coconut source)
        rest_a, rest_b, suffix = stripCommonSuffix(a, b)  #265 (line in Coconut source)
        return (  #266 (line in Coconut source)
            suffix == commonSuffix(a, b) == commonSuffix(b, a)  #267 (line in Coconut source)
            and mappend(rest_a, suffix) == a  #268 (line in Coconut source)
            and mappend(rest_b, suffix) == b  #269 (line in Coconut source)
            and all(  #270 (line in Coconut source)
                (isSuffixOf(x, suffix)  #271 (line in Coconut source)
                for x in xs  #272 (line in Coconut source)
                if isSuffixOf(x, a) and isSuffixOf(x, b))))  #273 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(common, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #264 (line in Coconut source)


    assert _failing(strips, xs, xs) == []  #277 (line in Coconut source)
    assert _failing(lambda a, b: isSuffixOf(a, mappend(b, a)), xs, xs) == []  #278 (line in Coconut source)
    assert _failing(common, xs, xs) == []  #279 (line in Coconut source)



@_types({**_COMMUTATIVE, **_BOOLS, **_INTS})  #282 (line in Coconut source)
@_coconut_lazy_annotated  #283 (line in Coconut source)
def test_reductive(xs: T.Any) -> None:  #283 (line in Coconut source)
    def takes(a: T.Any, b: T.Any) -> bool:  #284 (line in Coconut source)
        _coconut_case_match_to_4 = (_coconut_op_U3c_U2f_U3e)(a, b)  #284 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #285 (line in Coconut source)
        if TYPE_CHECKING:  #285 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #285 (line in Coconut source)
            rest = _coconut_sentinel  #285 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Just):  #285 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #285 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #285 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_6[0]  #285 (line in Coconut source)
                _coconut_case_match_check_4 = True  #285 (line in Coconut source)
        if _coconut_case_match_check_4:  #285 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #285 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #285 (line in Coconut source)
            return (mappend(rest, b) == a == mappend(b, rest)  #286 (line in Coconut source)
                and Just(rest) == stripPrefix(b, a) == stripSuffix(b, a))  #287 (line in Coconut source)
        return all((mappend(x, b) != a for x in xs)) and not isPrefixOf(b, a)  #289 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(takes, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #284 (line in Coconut source)


    assert _failing(takes, xs, xs) == []  #291 (line in Coconut source)



@_types(_COMMUTATIVE)  #294 (line in Coconut source)
@_coconut_lazy_annotated  #295 (line in Coconut source)
def test_gcd_lcm_and_monus(xs: T.Any) -> None:  #295 (line in Coconut source)
    none = (asTypeOf)(mempty, xs[0])  #296 (line in Coconut source)
    laws: _coconut.typing.Sequence[T.Any] = [  #297 (line in Coconut source)
        lambda a: gcd(a, a) == a == lcm(a, a) and gcd(none, a) == none == gcd(a, none),  #298 (line in Coconut source)
        lambda a: lcm(none, a) == a == lcm(a, none),  #299 (line in Coconut source)
        lambda a: monus(a, a) == none and monus(none, a) == none and monus(a, none) == a]  #300 (line in Coconut source)
    laws2: _coconut.typing.Sequence[T.Any] = [  #302 (line in Coconut source)
        lambda a, b: gcd(a, b) == gcd(b, a) and lcm(a, b) == lcm(b, a),  #303 (line in Coconut source)
        lambda a, b: (isinstance)(((_coconut_op_U3c_U2f_U3e)(  #304 (line in Coconut source)
        a, gcd(a, b))),  #307 (line in Coconut source)
        Just) and (  #304 (line in Coconut source)
        isinstance)(((_coconut_op_U3c_U2f_U3e)(  #306 (line in Coconut source)
        lcm(a, b), a)),  #307 (line in Coconut source)
        Just), lambda a, b:  #306 (line in Coconut source)
        lcm(a, gcd(a, b)) == a == gcd(a, lcm(a, b)),  #307 (line in Coconut source)
        lambda a, b: mappend(a, monus(b, a)) == mappend(b, monus(a, b)),  #308 (line in Coconut source)
        lambda a, b: (monus(b, a)) == stripPrefixOverlap(a, b) == stripSuffixOverlap(a, b)]  #309 (line in Coconut source)
    laws3: _coconut.typing.Sequence[T.Any] = [  #311 (line in Coconut source)
        lambda a, b, c: gcd(a, gcd(b, c)) == gcd(gcd(a, b), c),  #312 (line in Coconut source)
        lambda a, b, c: lcm(a, lcm(b, c)) == lcm(lcm(a, b), c),  #313 (line in Coconut source)
        lambda a, b, c: mappend(a, gcd(b, c)) == gcd(mappend(a, b), mappend(a, c)),  #314 (line in Coconut source)
        lambda a, b, c: gcd(a, lcm(b, c)) == lcm(gcd(a, b), gcd(a, c)),  #315 (line in Coconut source)
        lambda a, b, c: monus(monus(a, b), c) == monus(a, mappend(b, c))]  #316 (line in Coconut source)
    assert [_failing(law, xs) for law in laws] == [[],] * 3  #318 (line in Coconut source)
    assert [_failing(law, xs, xs) for law in laws2] == [[],] * 5  #319 (line in Coconut source)
    assert [_failing(law, xs, xs, xs) for law in laws3] == [[],] * 5  #320 (line in Coconut source)



@_types(_OVERLAPPING)  #323 (line in Coconut source)
@_coconut_lazy_annotated  #324 (line in Coconut source)
def test_overlap(xs: T.Any) -> None:  #324 (line in Coconut source)
    def overlaps(a: T.Any, b: T.Any) -> bool:  #325 (line in Coconut source)
        before, both, after = stripOverlap(a, b)  #326 (line in Coconut source)
        return (  #327 (line in Coconut source)
            both == overlap(a, b)  #328 (line in Coconut source)
            and after == stripPrefixOverlap(a, b)  #329 (line in Coconut source)
            and before == stripSuffixOverlap(b, a)  #330 (line in Coconut source)
            and mappend(before, both) == a  #331 (line in Coconut source)
            and mappend(both, after) == b)  #332 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlaps, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #325 (line in Coconut source)


    none = (asTypeOf)(mempty, xs[0])  #335 (line in Coconut source)
    assert _failing(overlaps, xs, xs) == []  #336 (line in Coconut source)
    assert _failing(  #337 (line in Coconut source)
        lambda a: overlap(a, a) == a and overlap(a, none) == none == overlap(none, a), xs  #338 (line in Coconut source)
        ) == []  #339 (line in Coconut source)


# Textual:



@_types(_TEXTUAL)  #345 (line in Coconut source)
@_coconut_lazy_annotated  #346 (line in Coconut source)
def test_textual(xs: T.Any) -> None:  #346 (line in Coconut source)
    @_coconut_tco  #347 (line in Coconut source)
    def parts(x: T.Any) -> T.List[T.Any]:  #347 (line in Coconut source)
        return _coconut_tail_call_of(X.foldr)(lambda other, l: [(0, other), *l], lambda c, l: [(1, c), *l], [], x)  #348 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parts, None, lambda: {"T": lambda: T})  #347 (line in Coconut source)


    def chars(x: T.Any) -> T.List[str]:  #350 (line in Coconut source)
        return [c for is_char, c in parts(x) if is_char]  #350 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(chars, None, lambda: {"T": lambda: T, "str": lambda: str})  #350 (line in Coconut source)


    def others(x: T.Any) -> _coconut.typing.Sequence[T.Any]:  #352 (line in Coconut source)
        return [part for is_char, part in parts(x) if not is_char]  #352 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(others, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #352 (line in Coconut source)


    @_coconut_tco  #354 (line in Coconut source)
    def made(like: T.Any, text: str) -> T.Any:  #354 (line in Coconut source)
        return _coconut_tail_call_of(X.fromText)(like, text)  #354 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(made, None, lambda: {"T": lambda: T, "str": lambda: str})  #354 (line in Coconut source)


    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #356 (line in Coconut source)
        if TYPE_CHECKING:  #356 (line in Coconut source)
            x = _coconut.typing.cast(_coconut.typing.Any, None)  #356 (line in Coconut source)
        else:  #356 (line in Coconut source)
            try: x = _coconut_lambda_locals_0['x'] if 'x' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #356 (line in Coconut source)
            except _coconut.NameError: pass  #356 (line in Coconut source)
        if TYPE_CHECKING:  #356 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(not c or p.isalpha()) for [c,  #374 (line in Coconut source)
                p] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #369 (line in Coconut source)
        else:  #356 (line in Coconut source)
            @_coconut_tco  #356 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #356 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #356 (line in Coconut source)
                if TYPE_CHECKING:  #356 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_sentinel  #356 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #356 (line in Coconut source)
                    c = _coconut_sentinel  #356 (line in Coconut source)
                    p = _coconut_sentinel  #356 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #356 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #356 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #356 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((c, p))', _coconut_match_args, _coconut_match_kwargs)  #356 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #356 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #356 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((c, p))', _coconut_match_args, _coconut_match_kwargs)  #356 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_7[0]  #356 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_7[1]  #356 (line in Coconut source)
                if _coconut_match_kwargs:  #356 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((c, p))', _coconut_match_args, _coconut_match_kwargs)  #356 (line in Coconut source)
                c = _coconut_match_set_name_c  #356 (line in Coconut source)
                p = _coconut_match_set_name_p  #356 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #356 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((c, p))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #356 (line in Coconut source)
                if not c:  #374 (line in Coconut source)
                    return True  #374 (line in Coconut source)
                return _coconut_tail_call_of(p.isalpha)()  #374 (line in Coconut source)

        return _coconut_lambda_0  #356 (line in Coconut source)
    laws: _coconut.typing.Sequence[T.Any] = [  #356 (line in Coconut source)
        lambda x: X.foldl(lambda l, o: [*l, (0, o)], lambda l, c: [*l, (1, c)], [], x) == parts(x),  #357 (line in Coconut source)
        lambda x: X.foldl(  #358 (line in Coconut source)
            mappend, lambda acc, c: mappend(acc, X.singleton(x, c)), (asTypeOf)(mempty, x), x) == x,  #359 (line in Coconut source)
        lambda x: X.foldl_((_coconut.operator.add), "", x) == "".join(chars(x)) == X.foldr_((_coconut.operator.add), "", x),  #361 (line in Coconut source)
        lambda x: X.map(ident, x) == x == X.concatMap(_coconut_partial(X.singleton, x), x) == X.scanl1(  #362 (line in Coconut source)
            lambda _, c: c, x),  #363 (line in Coconut source)
        lambda x: X.scanr1(lambda c, _: c, x) == x and X.mapAccumL((_coconut_comma_op), 0, x) == (0, x),  #365 (line in Coconut source)
        lambda x: chars(X.scanl(min, "Z", x)) == list(scan(min, chars(x), "Z")),  #366 (line in Coconut source)
        lambda x: chars(X.scanr(min, "Z", x)) == list(scan(min, chars(x)[::-1], "Z"))[::-1],  #367 (line in Coconut source)
        lambda x: others(X.scanl(min, "Z", x)) == others(x) == others(X.scanr(max, "Z", x)),  #368 (line in Coconut source)
        lambda x: X.toString(lambda _: "?", x) == "".join([_coconut_comp_p if _coconut_comp_c else "?" for _coconut_comp_c, _coconut_comp_p in parts(x)]),  #369 (line in Coconut source)
        lambda x: X.any(((lambda _coconut_obj: _coconut_obj.isalpha()) if TYPE_CHECKING else _coconut.operator.methodcaller("isalpha")), x) == any((c.isalpha() for c in chars(x))),  #370 (line in Coconut source)
        lambda x: X.all(((lambda _coconut_obj: _coconut_obj.isalpha()) if TYPE_CHECKING else _coconut.operator.methodcaller("isalpha")), x) == all((c.isalpha() for c in chars(x))),  #371 (line in Coconut source)
        lambda x: all((X.elem(c, x) for c in chars(x))) and not X.elem("z", x),  #372 (line in Coconut source)
        lambda x: parts(X.takeWhile(lambda _: True, ((lambda _coconut_obj: _coconut_obj.isalpha()) if TYPE_CHECKING else _coconut.operator.methodcaller("isalpha")), x)) ==  #373 (line in Coconut source)
            ((list)((takewhile)((((lambda _coconut_lambda_arg_0: ([(not c or p.isalpha()) for [c, p] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: x, ))))), parts(x)))),  #374 (line in Coconut source)
        lambda x: X.span_(True, ((lambda _coconut_obj: _coconut_obj.isalpha()) if TYPE_CHECKING else _coconut.operator.methodcaller("isalpha")), x) == X.break__(False, lambda c: not c.isalpha(), x),  #376 (line in Coconut source)
        lambda x: X.span_(False, ((lambda _coconut_obj: _coconut_obj.isalpha()) if TYPE_CHECKING else _coconut.operator.methodcaller("isalpha")), x) == (  #377 (line in Coconut source)
            X.takeWhile_(False, ((lambda _coconut_obj: _coconut_obj.isalpha()) if TYPE_CHECKING else _coconut.operator.methodcaller("isalpha")), x), X.dropWhile_(False, ((lambda _coconut_obj: _coconut_obj.isalpha()) if TYPE_CHECKING else _coconut.operator.methodcaller("isalpha")), x)),  #378 (line in Coconut source)
        lambda x: X.dropWhile(lambda _: False, lambda _: False, x) == x,  #380 (line in Coconut source)
        lambda x: X.spanMaybe_(0, lambda n, _: Just(n + 1), x) == (  #381 (line in Coconut source)
            x,  #382 (line in Coconut source)
            (asTypeOf)(mempty, x),  #383 (line in Coconut source)
            len(chars(x))),  #384 (line in Coconut source)
        lambda x: sum(map(F.length, X.split(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), x))) + sum(  #386 (line in Coconut source)
            (c.isdigit() for c in chars(x))) ==  #387 (line in Coconut source)
        F.length(x),  #388 (line in Coconut source)
        lambda x: X.toString(repr, made(x, "né")) == "né" and F.length(made(x, "né")) == 2,  #389 (line in Coconut source)
        lambda x: X.splitCharacterPrefix(made(x, "né")) == Just(("n", made(x, "é"))),  #390 (line in Coconut source)
        lambda x: X.map(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), made(x, "né")) == made(x, "NÉ")]  #391 (line in Coconut source)
    assert [_failing(law, xs) for law in laws] == [[],] * len(laws)  #393 (line in Coconut source)



def test_textual_types() -> None:  #396 (line in Coconut source)
    assert X.fromText(str, "ab") == "ab"  #397 (line in Coconut source)
    assert X.fromText(list, "ab") == ["a", "b"]  #398 (line in Coconut source)
    assert X.fromText(Seq, "ab") == Seq("a", "b")  #399 (line in Coconut source)
    assert X.fromText(ByteStringUTF8, "é") == ByteStringUTF8("é".encode())  #400 (line in Coconut source)
    assert X.fromText(LinePositioned, "ab") == LinePositioned(0, 0, -1, "ab")  #401 (line in Coconut source)
    assert X.find(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), ["a", 5, "7"]) == Just("7")  #402 (line in Coconut source)
    assert X.mapAccumL(lambda n, c: (n + 1, c * (n + 1)), 0, "abc") == (3, "abbccc")  #403 (line in Coconut source)
    assert X.mapAccumR(lambda n, c: (n + 1, c * (n + 1)), 0, "abc") == (3, "aaabbc")  #404 (line in Coconut source)
    assert "TextualMonoid" in str(raised(lambda: X.characterPrefix(5)))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_textual_types)  #396 (line in Coconut source)


def test_utf8() -> None:  #408 (line in Coconut source)
    text = ByteStringUTF8("né\n1".encode() + bytes([255, 0xc3]))  #409 (line in Coconut source)
    assert show(text) == '"né\\10\\&1\\[255]\\[195]"'  #410 (line in Coconut source)
    assert F.length(text) == 6  #411 (line in Coconut source)
    assert F.reverse(text) == ByteStringUTF8(b"\xc3\xff1\n" + "én".encode())  #412 (line in Coconut source)
    whole = "aé日😀".encode()  #413 (line in Coconut source)
    pieces = [decode(whole[:n]) for n in range(len(whole) + 1)]  #414 (line in Coconut source)
    assert [part.getBytes + rest for part, rest in pieces] == [  #415 (line in Coconut source)
        whole[:n] for n in range(len(whole) + 1)]  #416 (line in Coconut source)
    assert [part.getBytes.decode() for part, _ in pieces] == [  #418 (line in Coconut source)
        "", "a", "a", "aé", "aé", "aé", "aé日", "aé日", "aé日", "aé日", "aé日😀"]  #419 (line in Coconut source)


# Positions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_utf8)  #408 (line in Coconut source)


def test_positions() -> None:  #426 (line in Coconut source)
    text = X.fromText(LinePositioned, "ab\n\tc\r\nd")  #427 (line in Coconut source)
    assert [(line(f), column(f), extract(f)) for f in F.factors(text)] == [  #428 (line in Coconut source)
        (0, 1, "a"),  #429 (line in Coconut source)
        (0, 2, "b"),  #430 (line in Coconut source)
        (0, 3, "\n"),  #431 (line in Coconut source)
        (1, 1, "\t"),  #432 (line in Coconut source)
        (1, 9, "c"),  #433 (line in Coconut source)
        (1, 10, "\r"),  #434 (line in Coconut source)
        (1, 1, "\n"),  #435 (line in Coconut source)
        (2, 1, "d")]  #436 (line in Coconut source)
    places = [(position(f), line(f), column(f)) for f in F.factors(text)]  #438 (line in Coconut source)
    assert [(position(t), line(t), column(t)) for t in F.tails(text)[:-1]] == places  #439 (line in Coconut source)
    assert [  #440 (line in Coconut source)
        (position(t), line(t), column(t))  #441 (line in Coconut source)
        for n in range(8)  #442 (line in Coconut source)
        for t in [F.drop(n, text),]  #443 (line in Coconut source)
        ] == places  #444 (line in Coconut source)
    lines = X.split((_coconut_complex_partial(_coconut.operator.eq, {1: "\n"}, 2, ())), text)  #445 (line in Coconut source)
    assert list(map(show, lines)) == [  #446 (line in Coconut source)
        '"ab"',  #447 (line in Coconut source)
        'Line 1, column 1: "\\tc\\r"',  #448 (line in Coconut source)
        'Line 2, column 1: "d"']  #449 (line in Coconut source)
    assert [show(rest) for rest in stripPrefix(X.fromText(text, "ab"), text)] == [  #451 (line in Coconut source)
        'Line 0, column 3: "\\n\\tc\\r\\nd"',]  #452 (line in Coconut source)
    # joining pieces that were next to each other finds where they were from:
    assert [  #455 (line in Coconut source)
        (position(whole), line(whole), column(whole))  #456 (line in Coconut source)
        for n in range(1, 8)  #457 (line in Coconut source)
        for whole in [  #458 (line in Coconut source)
            mappend(LinePositioned.__pure__("ab\n\tc\r\nd"[:n]), F.drop(n, text)),]  #459 (line in Coconut source)
        ] == [(0, 0, 1),] * 7  #461 (line in Coconut source)
    offsets = OffsetPositioned(5, [1, 2, 3])  #462 (line in Coconut source)
    assert list(map(show, F.factors(offsets))) == ["5: [1]", "6: [2]", "7: [3]"]  #463 (line in Coconut source)
    assert show(mappend(OffsetPositioned.__pure__([0,]), offsets)) == "4: [0,1,2,3]"  #464 (line in Coconut source)
    assert position(commonSuffix(offsets, OffsetPositioned(1, [2, 3]))) == 1  #465 (line in Coconut source)
    assert show(F.reverse(offsets)) == "5: [3,2,1]"  #466 (line in Coconut source)


# Examples, and what isn't allowed:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_positions)  #426 (line in Coconut source)


def test_examples() -> None:  #472 (line in Coconut source)
    assert F.factors(Product(360)) == [Product(p) for p in (2, 2, 2, 3, 3, 5)]  #473 (line in Coconut source)
    assert F.factors(("ab", [1,])) == [("a", []), ("b", []), ("", [1,])]  #474 (line in Coconut source)
    assert F.splitAt(1, {2: "b", 1: "a"}) == ({1: "a"}, {2: "b"})  #475 (line in Coconut source)
    assert F.factors(Just("")) == [Just(""),] and F.factors(nothing) == []  #476 (line in Coconut source)
    assert stripPrefix({1: "a"}, {1: "a", 2: "b"}) == Just({2: "b"})  #477 (line in Coconut source)
    assert stripPrefix({1: "x"}, {1: "a", 2: "b"}) == nothing  #478 (line in Coconut source)
    assert stripSuffix({1: "x"}, {1: "a", 2: "b"}) == Just({1: "a", 2: "b"})  #479 (line in Coconut source)
    assert (_coconut_op_U3c_U2f_U3e)(Sum(3), Sum(5)) == Just(Sum(-2))  #480 (line in Coconut source)
    assert (_coconut_op_U3c_U2f_U3e)(Sum(Natural(3)), Sum(Natural(5))) == nothing  #481 (line in Coconut source)
    assert (cancelAddition(Natural(5), Natural(3)), cancelAddition(1.5, 2.0)) == (  #482 (line in Coconut source)
        Just(2),  #483 (line in Coconut source)
        Just(-0.5))  #484 (line in Coconut source)
    assert (stripCommonPrefix)(("ab", "x"), ("ac", "xy")) == (  #486 (line in Coconut source)
        ("a", "x"),  #487 (line in Coconut source)
        ("b", ""),  #488 (line in Coconut source)
        ("c", "y"))  #489 (line in Coconut source)
    assert stripOverlap("abcd", "cdef") == ("ab", "cd", "ef")  #491 (line in Coconut source)
    assert monus(Just(Sum(3)), Just(Sum(3))) == nothing  #492 (line in Coconut source)
    assert stripPrefix(mempty, "ab") == Just("ab") and commonPrefix("ab", mempty) == ""  #493 (line in Coconut source)
    log: State[str, T.Any] = F.mapM_(lambda c: modify((_coconut_complex_partial(_coconut.operator.add, {1: (c + ".")}, 2, ()))), "abc")  #494 (line in Coconut source)
    assert execState(log, "") == "a.b.c."  #495 (line in Coconut source)
    assert F.mapM(lambda c: Just(c * 2), "ab") == Just("aabb")  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_examples)  #472 (line in Coconut source)


def test_no_instances() -> None:  #499 (line in Coconut source)
    errors = [  #500 (line in Coconut source)
        str(raised(thunk))  #501 (line in Coconut source)
        for thunk in (  #502 (line in Coconut source)
            lambda: F.factors(3),  #503 (line in Coconut source)
            lambda: stripPrefix(3, 4),  #504 (line in Coconut source)
            lambda: gcd("a", "b"),  #505 (line in Coconut source)
            lambda: stripPrefix(MonoidalMap({1: "a"}), MonoidalMap({1: "ab"})),  #506 (line in Coconut source)
            lambda: gcd(Sum(-1), Sum(2)),  #507 (line in Coconut source)
            lambda: stripPrefix(("a",), ("a", "b")))]  #508 (line in Coconut source)
    assert errors == [  #511 (line in Coconut source)
        "no Factorial instance for <class 'int'>",  #512 (line in Coconut source)
        "no LeftReductive instance for <class 'int'>",  #513 (line in Coconut source)
        "no GCDMonoid instance for <class 'str'>",  #514 (line in Coconut source)
        "no LeftReductive instance for <class 'prelude.Data.Map.Monoidal.MonoidalMap'>",  #515 (line in Coconut source)
        "expected a natural number, but got -1",  #516 (line in Coconut source)
        "tuples must have the same length"]  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_no_instances)  #499 (line in Coconut source)


def test_mempty_of_wrappers() -> None:  #521 (line in Coconut source)
    """A wrapper's mempty takes what's inside it from the value that it's compared with."""  #522 (line in Coconut source)
    assert (asTypeOf)(mempty, Dual("a")) == Dual("")  #523 (line in Coconut source)
    assert (asTypeOf)(mempty, Identity([1,])) == Identity([])  #524 (line in Coconut source)
    assert (asTypeOf)(mempty, Down("a")) == Down("")  #525 (line in Coconut source)
    assert (asTypeOf)(mempty, Const(Sum(2))) == Const(Sum(0))  #526 (line in Coconut source)
    assert (asTypeOf)(mempty, Dual(Dual(["a",]))) == Dual(Dual([]))  #527 (line in Coconut source)
    # what's inside isn't a Monoid, so there's nothing to take:
    assert show((asTypeOf)(mempty, Sum(2))) == "Sum {getSum = 0}"  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mempty_of_wrappers)  #521 (line in Coconut source)


def test_ints_with_other_types() -> None:  #532 (line in Coconut source)
    """Fixed-width ints and naturals leave arithmetic with anything but ints to the other type."""  #533 (line in Coconut source)
    assert [0,] * Natural(2) == [0, 0] == Natural(2) * [0,]  #534 (line in Coconut source)
    assert "ab" * Int8(2) == "abab"  #535 (line in Coconut source)
    assert Natural(1) + 0.5 == 1.5 == 0.5 + Int8(1)  #536 (line in Coconut source)
    assert Int8(3) * Fraction(1, 2) == Fraction(3, 2)  #537 (line in Coconut source)
    assert type(Int8(100) + 100) is Int8 and Int8(100) + 100 == -56  #538 (line in Coconut source)
    assert type(1 + Natural(1)) is Natural  #539 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ints_with_other_types)  #532 (line in Coconut source)
