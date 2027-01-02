#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf7770c88

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/SBV/Tools/Polynomial.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SBV.Tools.Polynomial: polynomials whose coefficients are bits, as words, which is arithmetic
in the fields GF(2^n); and the checksums made from them (CRCs). Everything here works for symbolic
words, and for words of Data.Word.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
from itertools import zip_longest as _zip_longest  #8 (line in Coconut source)

from prelude.base.types import error  #10 (line in Coconut source)
from prelude.Data.SBV.Core.Data import isConcrete  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import literalOf  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBool  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBV  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import toValue  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import unliteral  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KBounded  #19 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import kindOfType  #19 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import showBaseKind  #19 (line in Coconut source)
from prelude.Data.SBV.Core.Model import blastBE  #20 (line in Coconut source)
from prelude.Data.SBV.Core.Model import blastLE  #20 (line in Coconut source)
from prelude.Data.SBV.Core.Model import Condition  #20 (line in Coconut source)
from prelude.Data.SBV.Core.Model import condition  #20 (line in Coconut source)
from prelude.Data.SBV.Core.Model import fromBitsBE  #20 (line in Coconut source)
from prelude.Data.SBV.Core.Model import fromBitsLE  #20 (line in Coconut source)
from prelude.Data.SBV.Core.Model import fromBool  #20 (line in Coconut source)
from prelude.Data.SBV.Core.Model import ite  #20 (line in Coconut source)
from prelude.typevars import TypeForm  #23 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)

def polynomial(tp: TypeForm[_coconut_typevar_A_0], powers: _coconut.typing.Iterable[int]) -> _coconut_typevar_A_0:  #26 (line in Coconut source)
    """
    polynomial :: Polynomial a => [Int] -> a
    -- the polynomial with these powers of x, as a word of a type: polynomial(Word8, [4, 3, 1, 0])
    """  #30 (line in Coconut source)
    return T.cast(T.Any, toValue(kindOfType(tp), sum((1 << i for i in frozenset(powers)))))  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polynomial)  #26 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #34 (line in Coconut source)

def pAdd(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #34 (line in Coconut source)
    """
    pAdd :: Polynomial a => a -> a -> a
    """  #37 (line in Coconut source)
    return T.cast(T.Any, x) ^ y  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pAdd)  #34 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def pMult(x: T.Any, y: T.Any, reduction: _coconut.typing.Iterable[int]) -> T.Any:  #41 (line in Coconut source)
    """
    pMult :: Polynomial a => (a, a, [Int]) -> a
    -- a product, modulo the polynomial with some powers (nothing is taken off without any)
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(_as_given)(x, _times(_symbolic(x), _symbolic(y), list(reduction)))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pMult)  #41 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def _times(x: SBV[T.Any], y: SBV[T.Any], powers: T.List[int]) -> SBV[T.Any]:  #49 (line in Coconut source)
    size = _size(x)  #50 (line in Coconut source)
    modulus = [fromBool(i in powers) for i in range(max(powers, default=0) + 1)]  #51 (line in Coconut source)
    product: T.List[SBool] = reduce(  #52 (line in Coconut source)
        lambda total, item: ites(  #53 (line in Coconut source)
            item[1], addPoly([*([fromBool(False),] * item[0]), *blastLE(x)], total), total),  #54 (line in Coconut source)
        enumerate(blastLE(y)),  #56 (line in Coconut source)
        T.cast(T.Any, []))  #57 (line in Coconut source)
    rest = mdp(_padded(2 * size, product), _padded(2 * size, modulus))[1]  #59 (line in Coconut source)
    return _coconut_tail_call_of(fromBitsLE)(T.cast(T.Any, x.kind), _padded(size, rest))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times)  #49 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #63 (line in Coconut source)

def pDivMod(x: _coconut_typevar_A_2, y: _coconut_typevar_A_2) -> (_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_A_2]):  #63 (line in Coconut source)
    """
    pDivMod :: Polynomial a => a -> a -> (a, a)
    -- a quotient and a remainder, which are 0 and the first polynomial for a divisor of 0
    """  #67 (line in Coconut source)
    _coconut_where_quotient_0, _coconut_where_rest_0 = _divided(_symbolic(x), _symbolic(y))  #69 (line in Coconut source)


    return T.cast(T.Any, (_as_given(x, _coconut_where_quotient_0), _as_given(x, _coconut_where_rest_0)))  #68 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pDivMod)  #63 (line in Coconut source)


def _divided(x: SBV[T.Any], y: SBV[T.Any]) -> (_coconut.typing.Tuple[SBV[T.Any], SBV[T.Any]]):  #72 (line in Coconut source)
    _coconut_where_quotient_1, _coconut_where_rest_1 = mdp(blastLE(x), blastLE(y)) if _size(x) else ([], [])  #76 (line in Coconut source)
    _coconut_where_word_0 = lambda xs: fromBitsLE(T.cast(T.Any, x.kind), _padded(_size(x), xs))  #77 (line in Coconut source)


    return (ite(y == 0, literalOf(x.kind, 0), _coconut_where_word_0(_coconut_where_quotient_1)),  #73 (line in Coconut source)
        ite(y == 0, x, _coconut_where_word_0(_coconut_where_rest_1)))  #74 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divided)  #72 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #80 (line in Coconut source)

def pDiv(x: _coconut_typevar_A_3, y: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #80 (line in Coconut source)
    """
    pDiv :: Polynomial a => a -> a -> a
    """  #83 (line in Coconut source)
    return pDivMod(x, y)[0]  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pDiv)  #80 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #87 (line in Coconut source)

def pMod(x: _coconut_typevar_A_4, y: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #87 (line in Coconut source)
    """
    pMod :: Polynomial a => a -> a -> a
    """  #90 (line in Coconut source)
    return pDivMod(x, y)[1]  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pMod)  #87 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def showPoly(x: T.Any) -> str:  #94 (line in Coconut source)
    """
    showPoly :: Polynomial a => a -> String
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(showPolynomial)(False, x)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showPoly)  #94 (line in Coconut source)


def showPolynomial(typed: bool, x: T.Any) -> str:  #101 (line in Coconut source)
    """
    showPolynomial :: Polynomial a => Bool -> a -> String
    -- a polynomial as x^4 + x + 1, maybe with the field that it's in
    """  #105 (line in Coconut source)
    _coconut_where_word_1 = _symbolic(x)  #112 (line in Coconut source)


    return repr(_coconut_where_word_1) if not isConcrete(_coconut_where_word_1) else (  #106 (line in Coconut source)
        " + ".join(  #107 (line in Coconut source)
            ["1" if i == 0 else "x" if i == 1 else f"x^{i}"  #108 (line in Coconut source)
            for i in reversed(range(_size(_coconut_where_word_1))) if int(_coconut_where_word_1.info) >> i & 1]  #109 (line in Coconut source)
        ) or "0"  #110 (line in Coconut source)
        ) + (f" :: GF(2^{_size(_coconut_where_word_1)})" if typed else "")  #111 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showPolynomial)  #101 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _symbolic(x: T.Any) -> SBV[T.Any]:  #115 (line in Coconut source)
    if (isinstance)(x, SBV):  #116 (line in Coconut source)
        return x  #116 (line in Coconut source)
    return _coconut_tail_call_of(literalOf)(kindOfType(type(x)), x)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symbolic)  #115 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def _as_given(example: T.Any, x: SBV[T.Any]) -> T.Any:  #119 (line in Coconut source)
    if (isinstance)(example, SBV):  #120 (line in Coconut source)
        return x  #120 (line in Coconut source)
    return _coconut_tail_call_of(unliteral)(x)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_given)  #119 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def _size(x: SBV[T.Any]) -> int:  #123 (line in Coconut source)
    if (isinstance)(x.kind, KBounded):  #123 (line in Coconut source)
        return x.kind.size  #123 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #123 (line in Coconut source)
        f"Data.SBV.Tools.Polynomial: expected a word, not {showBaseKind(x.kind)}")  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_size)  #123 (line in Coconut source)


def _padded(size: int, xs: T.List[SBool]) -> T.List[SBool]:  #128 (line in Coconut source)
    return [*xs[:size], *([fromBool(False),] * (size - len(xs)))]  #129 (line in Coconut source)


# With lists of bits, from the lowest one:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padded)  #128 (line in Coconut source)


def addPoly(xs: T.List[SBool], ys: T.List[SBool]) -> T.List[SBool]:  #135 (line in Coconut source)
    """
    addPoly :: [SBool] -> [SBool] -> [SBool]
    """  #138 (line in Coconut source)
    return [x if y is None else y if x is None else x ^ y for x, y in _zip_longest(xs, ys)]  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addPoly)  #135 (line in Coconut source)


def ites(test: Condition, xs: T.List[SBool], ys: T.List[SBool]) -> T.List[SBool]:  #142 (line in Coconut source)
    """
    ites :: SBool -> [SBool] -> [SBool] -> [SBool]
    -- one list of bits or the other, where the shorter one goes on with 0s
    """  #146 (line in Coconut source)
    return [  #147 (line in Coconut source)
        ite(  #148 (line in Coconut source)
            test,  #149 (line in Coconut source)
            fromBool(False) if x is None else x,  #150 (line in Coconut source)
            fromBool(False) if y is None else y)  #151 (line in Coconut source)
        for x, y in _zip_longest(xs, ys)]  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ites)  #142 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def mdp(xs: T.List[SBool], ys: T.List[SBool]) -> (_coconut.typing.Tuple[T.List[SBool], T.List[SBool]]):  #157 (line in Coconut source)
    """
    mdp :: [SBool] -> [SBool] -> ([SBool], [SBool])
    -- a quotient and a remainder: of the divisions by each degree that the divisor can have, the
    --  one for its highest bit that's set
    """  #162 (line in Coconut source)
    top = _degree(xs)  #163 (line in Coconut source)

    def go(n: int) -> (_coconut.typing.Tuple[T.List[SBool], T.List[SBool]]):  #165 (line in Coconut source)
        bits, rest = _subtracting(  #166 (line in Coconut source)
            top - n + 1, top, xs, [fromBool(False),] * (top - n) + ys)  #167 (line in Coconut source)
        if n == 0 or unliteral(ys[n]) is True:  #169 (line in Coconut source)
            return (bits[::-1], rest)  #170 (line in Coconut source)
        other_bits, other_rest = go(n - 1)  #171 (line in Coconut source)
        return (ites(ys[n], bits[::-1], other_bits), ites(ys[n], rest, other_rest))  #172 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "T": lambda: T, "SBool": lambda: SBool})  #165 (line in Coconut source)


    return _coconut_tail_call_of(go)(_degree(ys))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mdp)  #157 (line in Coconut source)


def _degree(xs: T.List[SBool]) -> int:  #177 (line in Coconut source)
    """The place of the highest bit that can be set."""  #178 (line in Coconut source)
    return next((i for i in reversed(range(len(xs))) if unliteral(xs[i]) is not False), 0)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_degree)  #177 (line in Coconut source)


def _subtracting(  #182 (line in Coconut source)
    n: int,  #183 (line in Coconut source)
    i: int,  #184 (line in Coconut source)
    xs: T.List[SBool],  #185 (line in Coconut source)
    ys: T.List[SBool]) -> (  #186 (line in Coconut source)
    _coconut.typing.Tuple[T.List[SBool], T.List[SBool]]):  #187 (line in Coconut source)
    if n <= 0:  #188 (line in Coconut source)
        return ([], xs)  #189 (line in Coconut source)
    bit = xs[i] if 0 <= i < len(xs) else fromBool(False)  #190 (line in Coconut source)
    bits, rest = _subtracting(n - 1, i - 1, ites(bit, addPoly(xs, ys), xs), ys[1:])  #191 (line in Coconut source)
    return ([bit, *bits], rest)  #192 (line in Coconut source)


# Checksums:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_subtracting)  #182 (line in Coconut source)


def crcBV(n: int, message: _coconut.typing.Sequence[Condition], divisor: _coconut.typing.Sequence[Condition]) -> T.List[SBool]:  #198 (line in Coconut source)
    """
    crcBV :: Int -> [SBool] -> [SBool] -> [SBool]
    -- a checksum with so many bits, from a message's bits and a polynomial's, both from the
    --  highest one (the polynomial's own highest bit isn't needed)
    """  #203 (line in Coconut source)
    mask = list(map(condition, divisor))[-n:]  #204 (line in Coconut source)

    def step(now: T.List[SBool], bit: SBool) -> T.List[SBool]:  #206 (line in Coconut source)
        shifted = [*now[1:], bit]  #207 (line in Coconut source)
        return [  #208 (line in Coconut source)
            ite(now[0], x ^ y, x)  #209 (line in Coconut source)
            for x, y in zip(shifted, [*mask, *shifted[len(mask):]])]  #210 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T, "SBool": lambda: SBool})  #206 (line in Coconut source)


    return reduce(  #213 (line in Coconut source)
        step, [*map(condition, message), *([fromBool(False),] * n)], [fromBool(False),] * n)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(crcBV)  #198 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #218 (line in Coconut source)

@_coconut_tco  #221 (line in Coconut source)
def crc(n: int, message: SBV[T.Any], divisor: SBV[_coconut_typevar_A_5]) -> SBV[_coconut_typevar_A_5]:  #218 (line in Coconut source)
    """
    crc :: (SFiniteBits a, SFiniteBits b) => Int -> SBV a -> SBV b -> SBV b
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(fromBitsBE)(  #222 (line in Coconut source)
        T.cast(T.Any, divisor.kind), [  #223 (line in Coconut source)
            *([fromBool(False),] * (_size(divisor) - n)),  #225 (line in Coconut source)
            *crcBV(n, blastBE(message), blastBE(divisor))])  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(crc)  #218 (line in Coconut source)


__all__ = [  #231 (line in Coconut source)
    "addPoly",  #232 (line in Coconut source)
    "crc",  #233 (line in Coconut source)
    "crcBV",  #234 (line in Coconut source)
    "ites",  #235 (line in Coconut source)
    "mdp",  #236 (line in Coconut source)
    "pAdd",  #237 (line in Coconut source)
    "pDiv",  #238 (line in Coconut source)
    "pDivMod",  #239 (line in Coconut source)
    "pMod",  #240 (line in Coconut source)
    "pMult",  #241 (line in Coconut source)
    "polynomial",  #242 (line in Coconut source)
    "showPoly",  #243 (line in Coconut source)
    "showPolynomial"]  #244 (line in Coconut source)
