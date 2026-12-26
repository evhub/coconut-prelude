#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x410d1737

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/Poly/Sparse/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Poly.Sparse (from the poly package): polynomials that have only the coefficients that aren't
zero, for when the powers are far apart (see Data.Poly).

    X ** 1000 + 1                           # 1 * X^1000 + 1
    toPoly([(0, 1), (3, 2)])                # 2 * X^3 + 1

A Poly here is Data.Poly.Multi's MultiPoly in one variable.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Data.Euclidean import quotRem as _quotRem  #14 (line in Coconut source)
from prelude.Data.Poly import denseToSparse  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Data.Poly import sparseToDense  # NOQA (re-exported)  #15 (line in Coconut source)
import prelude.Data.Poly.Multi as _Multi  #16 (line in Coconut source)
from prelude.Data.Poly.Multi import MultiPoly  #17 (line in Coconut source)

#: type Poly v a = MultiPoly v 1 a
Poly = MultiPoly  #20 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #21 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    VPoly = _coconut.TypeAliasType("VPoly", 'MultiPoly[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    VPoly = _coconut_type_alias('VPoly', 'MultiPoly[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #21 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #22 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    UPoly = _coconut.TypeAliasType("UPoly", 'MultiPoly[_coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    UPoly = _coconut_type_alias('UPoly', 'MultiPoly[_coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #22 (line in Coconut source)



#: X :: (Eq a, Num a) => Poly v a
X: MultiPoly[T.Any] = _Multi.X  #26 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #29 (line in Coconut source)

@_coconut_tco  #33 (line in Coconut source)
def toPoly(terms: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, _coconut_typevar_A_2])]) -> MultiPoly[_coconut_typevar_A_2]:  #29 (line in Coconut source)
    """
    toPoly :: (Eq a, Num a) => v (Word, a) -> Poly v a
    -- from powers and their coefficients, which are added if a power is there twice
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(_Multi.toMultiPoly)((((power,), c) for power, c in terms))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPoly)  #29 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #37 (line in Coconut source)

def unPoly(p: MultiPoly[_coconut_typevar_A_3]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, _coconut_typevar_A_3])]:  #37 (line in Coconut source)
    """
    unPoly :: Poly v a -> v (Word, a)
    -- in the order of the powers
    """  #41 (line in Coconut source)
    return [(powers[0] if powers else 0, c) for powers, c in _Multi.unMultiPoly(p)]  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unPoly)  #37 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #45 (line in Coconut source)

@_coconut_tco  #49 (line in Coconut source)
def leading(p: MultiPoly[_coconut_typevar_A_4]) -> Maybe[(_coconut.typing.Tuple[int, _coconut_typevar_A_4])]:  #45 (line in Coconut source)
    """
    leading :: Poly v a -> Maybe (Word, a)
    -- the highest power and its coefficient
    """  #49 (line in Coconut source)
    if p:  #50 (line in Coconut source)
        return _coconut_tail_call_of(Just)(unPoly(p)[-1])  #50 (line in Coconut source)
    return nothing  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leading)  #45 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #53 (line in Coconut source)

@_coconut_tco  #57 (line in Coconut source)
def monomial(power: int, c: _coconut_typevar_A_5) -> MultiPoly[_coconut_typevar_A_5]:  #53 (line in Coconut source)
    """
    monomial :: (Eq a, Num a) => Word -> a -> Poly v a
    -- c * X^power
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(toPoly)([(power, c),])  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monomial)  #53 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #61 (line in Coconut source)

def scale(power: int, c: _coconut_typevar_A_6, p: MultiPoly[_coconut_typevar_A_6]) -> MultiPoly[_coconut_typevar_A_6]:  #61 (line in Coconut source)
    """
    scale :: (Eq a, Num a) => Word -> a -> Poly v a -> Poly v a
    -- p * c * X^power
    """  #65 (line in Coconut source)
    return p * monomial(power, c)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #61 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def eval(p: MultiPoly[_coconut_typevar_A_7], x: _coconut_typevar_A_7) -> _coconut_typevar_A_7:  #69 (line in Coconut source)
    """
    eval :: Num a => Poly v a -> a -> a
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(_Multi.eval)(p, [x,])  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eval)  #69 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def subst(p: MultiPoly[T.Any], q: T.Any) -> T.Any:  #76 (line in Coconut source)
    """
    subst :: (Eq a, Num a) => Poly v a -> Poly w a -> Poly w a
    -- p with q in the place of X
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(_Multi.subst)(p, [q,])  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subst)  #76 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def deriv(p: MultiPoly[_coconut_typevar_A_8]) -> MultiPoly[_coconut_typevar_A_8]:  #84 (line in Coconut source)
    """
    deriv :: (Eq a, Num a) => Poly v a -> Poly v a
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(_Multi.deriv)(0, p)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriv)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def integral(p: MultiPoly[T.Any]) -> MultiPoly[T.Any]:  #91 (line in Coconut source)
    """
    integral :: Fractional a => Poly v a -> Poly v a
    -- whose constant is zero. (Of ints, it has Fractions.)
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(_Multi.integral)(0, p)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integral)  #91 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def quotRemFractional(  #99 (line in Coconut source)
    p: MultiPoly[T.Any],  #100 (line in Coconut source)
    q: MultiPoly[T.Any]) -> (  #101 (line in Coconut source)
    _coconut.typing.Tuple[MultiPoly[T.Any], MultiPoly[T.Any]]):  #102 (line in Coconut source)
    """
    quotRemFractional :: (Eq a, Fractional a) => Poly v a -> Poly v a -> (Poly v a, Poly v a)
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_quotRem)(p, q)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quotRemFractional)  #99 (line in Coconut source)


__all__ = [  #109 (line in Coconut source)
    "Poly",  #110 (line in Coconut source)
    "VPoly",  #111 (line in Coconut source)
    "UPoly",  #112 (line in Coconut source)
    "X",  #113 (line in Coconut source)
    "denseToSparse",  #114 (line in Coconut source)
    "sparseToDense",  #115 (line in Coconut source)
    "toPoly",  #116 (line in Coconut source)
    "unPoly",  #117 (line in Coconut source)
    "leading",  #118 (line in Coconut source)
    "monomial",  #119 (line in Coconut source)
    "scale",  #120 (line in Coconut source)
    "eval",  #121 (line in Coconut source)
    "subst",  #122 (line in Coconut source)
    "deriv",  #123 (line in Coconut source)
    "integral",  #124 (line in Coconut source)
    "quotRemFractional"]  #125 (line in Coconut source)
