#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x91920a0a

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../../prelude-source/Test/QuickCheck/Classes/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.QuickCheck.Classes (the quickcheck-classes package): the laws of type
classes, as properties, to check an instance with. This has the classes that
aren't in base, with all of Test.QuickCheck.Classes.Base, which says how to use
them:

    lawsCheck(monoidLaws(Shape))
    lawsCheckOne(Shape, [eqLaws, semiringLaws, jsonLaws])
    assertLaws(monadLaws(Parser))                   # in a test
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)

from prelude.base.classes import alt  #14 (line in Coconut source)
from prelude.base.classes import asTypeOf  #14 (line in Coconut source)
from prelude.base.classes import empty  #14 (line in Coconut source)
from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import maybe  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #16 (line in Coconut source)
from prelude.Data.Aeson import encode  #16 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #16 (line in Coconut source)
from prelude.Data.Aeson import Value  #16 (line in Coconut source)
import prelude.Data.Euclidean as _E  #17 (line in Coconut source)
from prelude.Data.Functor.Apply import liftF2  #18 (line in Coconut source)
from prelude.Data.Functor.Apply import ap  #18 (line in Coconut source)
from prelude.Data.Semigroupoid import o  #19 (line in Coconut source)
import prelude.Data.Semiring as _S  #20 (line in Coconut source)
from prelude.Data.Semiring import one  #21 (line in Coconut source)
from prelude.Data.Semiring import plus  #21 (line in Coconut source)
from prelude.Data.Semiring import times  #21 (line in Coconut source)
from prelude.Data.Semiring import zero  #21 (line in Coconut source)
from prelude.Test.QuickCheck import conjoin  #22 (line in Coconut source)
from prelude.Test.QuickCheck import NonNegative  #22 (line in Coconut source)
from prelude.Test.QuickCheck import _coconut_op_U3d_U3d_U3d  #22 (line in Coconut source)
from prelude.Test.QuickCheck import _coconut_op_U3d_U3d_U3e  #22 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import _comparing  #23 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import _holding  #23 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import _law  #23 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import _small  #23 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import _squaring  #23 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import Laws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import Values  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import Linear  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import Quadratic  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import LinearTwo  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import eqLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import substitutiveEqLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import ordLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import semigroupLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import commutativeSemigroupLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import idempotentSemigroupLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import rectangularBandSemigroupLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import exponentialSemigroupLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import monoidLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import commutativeMonoidLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import semigroupMonoidLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import showLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import showReadLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import ixLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import isListLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import enumLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import boundedEnumLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import numLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import integralLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import bitsLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import functorLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import applicativeLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import monadLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import alternativeLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import monadPlusLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import monadFailLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import monadZipLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import contravariantLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import foldableLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import traversableLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import bifunctorLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import bifoldableLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import bitraversableLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import categoryLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import commutativeCategoryLaws  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import lawsCheck  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import lawsCheckOne  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import lawsCheckMany  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Test.QuickCheck.Classes.Base import assertLaws  # NOQA (re-exported)  #30 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def jsonLaws(tp: Values) -> Laws:  #78 (line in Coconut source)
    """
    jsonLaws :: (ToJSON a, FromJSON a, Show a, Arbitrary a, Eq a) => Proxy a -> Laws
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(Laws)("ToJSON/FromJSON", [  #82 (line in Coconut source)
        _law("Partial Isomorphism", "eitherDecode(tp, encode(a)) == Right(a)", [tp,], lambda a: ((_coconut_op_U3d_U3d_U3d)(  #83 (line in Coconut source)
            eitherDecode(T.cast(T.Any, tp), encode(a)), Right(a)))),  #84 (line in Coconut source)
        _law("Encoding Equals Value", "eitherDecode(Value, encode(a)) == Right(toJSON(a))", [tp,], lambda a: ((_coconut_op_U3d_U3d_U3d)(  #86 (line in Coconut source)
            eitherDecode(Value, encode(a)), Right(toJSON(a)))))])  #87 (line in Coconut source)


# Semirings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonLaws)  #78 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def semiringLaws(tp: Values) -> Laws:  #95 (line in Coconut source)
    """
    semiringLaws :: (Semiring a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #98 (line in Coconut source)
    _coconut_where_at_0 = lambda a, n: asTypeOf(_S.fromNatural(n), a)  #134 (line in Coconut source)
    _coconut_where_small_0 = NonNegative[int]  #135 (line in Coconut source)
    _coconut_where_natural_0 = lambda name, text, func: _law(name, text, [tp, _coconut_where_small_0, _coconut_where_small_0], lambda a, m, n: (  #136 (line in Coconut source)
        func(a, m.getNonNegative, n.getNonNegative)))  #137 (line in Coconut source)


    return _coconut_tail_call_of(Laws)("Semiring", [  #99 (line in Coconut source)
        _law("Additive Commutativity", "plus(a, b) == plus(b, a)", [tp,] * 2, lambda a, b: (_coconut_op_U3d_U3d_U3d)(plus(a, b), plus(b, a))),  #100 (line in Coconut source)
        _law("Additive Associativity", "plus(a, plus(b, c)) == plus(plus(a, b), c)", [tp,] * 3, lambda a, b, c: ((_coconut_op_U3d_U3d_U3d)(  #101 (line in Coconut source)
            plus(a, plus(b, c)), plus(plus(a, b), c)))),  #102 (line in Coconut source)
        _law("Additive Left Identity", "plus(zero, a) == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(plus(zero, a), a)),  #104 (line in Coconut source)
        _law("Additive Right Identity", "plus(a, zero) == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(plus(a, zero), a)),  #105 (line in Coconut source)
        _law("Multiplicative Associativity", "times(a, times(b, c)) == times(times(a, b), c)", [tp,] * 3, lambda a, b, c: ((_coconut_op_U3d_U3d_U3d)(  #106 (line in Coconut source)
            times(a, times(b, c)), times(times(a, b), c)))),  #107 (line in Coconut source)
        _law("Multiplicative Left Identity", "times(one, a) == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(times(one, a), a)),  #109 (line in Coconut source)
        _law("Multiplicative Right Identity", "times(a, one) == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(times(a, one), a)),  #110 (line in Coconut source)
        _law(  #111 (line in Coconut source)
            "Multiplication Left Distributes Over Addition", "times(a, plus(b, c)) == plus(times(a, b), times(a, c))",  #112 (line in Coconut source)
            [tp,] * 3, lambda a, b, c: (_coconut_op_U3d_U3d_U3d)(times(a, plus(b, c)), plus(times(a, b), times(a, c)))),  #113 (line in Coconut source)
        _law(  #115 (line in Coconut source)
            "Multiplication Right Distributes Over Addition", "times(plus(a, b), c) == plus(times(a, c), times(b, c))",  #116 (line in Coconut source)
            [tp,] * 3, lambda a, b, c: (_coconut_op_U3d_U3d_U3d)(times(plus(a, b), c), plus(times(a, c), times(b, c)))),  #117 (line in Coconut source)
        _law("Multiplicative Left Annihilation", "times(zero, a) == zero", [tp,], lambda a: ((_coconut_op_U3d_U3d_U3d)(  #119 (line in Coconut source)
            times(zero, a), asTypeOf(zero, a)))),  #120 (line in Coconut source)
        _law("Multiplicative Right Annihilation", "times(a, zero) == zero", [tp,], lambda a: ((_coconut_op_U3d_U3d_U3d)(  #122 (line in Coconut source)
            times(a, zero), asTypeOf(zero, a)))),  #123 (line in Coconut source)
        _coconut_where_natural_0("FromNatural Maps Zero", "fromNatural(0) == zero", lambda a, *_: (_coconut_op_U3d_U3d_U3d)(_coconut_where_at_0(a, 0), asTypeOf(zero, a))),  #125 (line in Coconut source)
        _coconut_where_natural_0("FromNatural Maps One", "fromNatural(1) == one", lambda a, *_: (_coconut_op_U3d_U3d_U3d)(_coconut_where_at_0(a, 1), asTypeOf(one, a))),  #126 (line in Coconut source)
        _coconut_where_natural_0("FromNatural Maps Plus", "fromNatural(m + n) == plus(fromNatural(m), fromNatural(n))", lambda a, m, n: ((_coconut_op_U3d_U3d_U3d)(_coconut_where_at_0(a,  #127 (line in Coconut source)
            m + n), plus(_coconut_where_at_0(a, m), _coconut_where_at_0(a, n))))),  #128 (line in Coconut source)
        _coconut_where_natural_0("FromNatural Maps Times", "fromNatural(m * n) == times(fromNatural(m), fromNatural(n))", lambda a, m, n: ((_coconut_op_U3d_U3d_U3d)(_coconut_where_at_0(a,  #130 (line in Coconut source)
            m * n), times(_coconut_where_at_0(a, m), _coconut_where_at_0(a, n)))))])  #131 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(semiringLaws)  #95 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def ringLaws(tp: Values) -> Laws:  #141 (line in Coconut source)
    """
    ringLaws :: (Ring a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(Laws)("Ring", [  #145 (line in Coconut source)
        _law(  #146 (line in Coconut source)
            "Additive Inverse",  #147 (line in Coconut source)
            "plus(negate(a), a) == zero",  #148 (line in Coconut source)
            [tp,],  #149 (line in Coconut source)
            lambda a: (_coconut_op_U3d_U3d_U3d)(plus(_S.negate(a), a), asTypeOf(zero, a))),])  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ringLaws)  #141 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def gcdDomainLaws(tp: Values) -> Laws:  #155 (line in Coconut source)
    """
    gcdDomainLaws :: (Eq a, GcdDomain a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #158 (line in Coconut source)
    _coconut_where_nonzero_0 = lambda x: not _S.isZero(x)  #184 (line in Coconut source)
    _coconut_where_divides_0 = lambda d, x: (isinstance)(_E.divide(x, d), Just)  #185 (line in Coconut source)


    return _coconut_tail_call_of(Laws)("GcdDomain", [  #159 (line in Coconut source)
        _law("divide1", "divide(times(x, y), y) == Just(x), unless y == zero", [tp,] * 2, lambda x, y: ((_coconut_op_U3d_U3d_U3e)(  #160 (line in Coconut source)
            _coconut_where_nonzero_0(y), (lambda: (_coconut_op_U3d_U3d_U3d)(_E.divide(times(x, y), y), Just(x)))))),  #161 (line in Coconut source)
        _law("divide2", "divide(x, y) == Just(z) implies x == times(z, y), unless y == zero", [tp,] * 2, lambda x, y: ((_coconut_op_U3d_U3d_U3e)(  #163 (line in Coconut source)
            _coconut_where_nonzero_0(y), (lambda: maybe(True, lambda z: (_coconut_op_U3d_U3d_U3d)(x, times(z, y)), _E.divide(x, y)))))),  #164 (line in Coconut source)
        _law("gcd1", "gcd(x, y) divides x and y, unless they're both zero", [tp,] * 2, lambda x, y: ((_coconut_op_U3d_U3d_U3e)(  #166 (line in Coconut source)
            (_coconut_where_nonzero_0(x) or _coconut_where_nonzero_0(y)), (lambda: ((lambda d: conjoin([_coconut_where_divides_0(d, x), _coconut_where_divides_0(d, y)])))(_E.gcd(x, y)))))),  #167 (line in Coconut source)
        _law("gcd2", "z divides gcd(times(x, z), times(y, z)), unless z == zero", [tp,] * 3, lambda x, y, z: ((_coconut_op_U3d_U3d_U3e)(  #169 (line in Coconut source)
            _coconut_where_nonzero_0(z), (lambda: _coconut_where_divides_0(z, _E.gcd(times(x, z), times(y, z))))))),  #170 (line in Coconut source)
        _law("lcm1", "x and y divide lcm(x, y), unless one is zero", [tp,] * 2, lambda x, y: ((_coconut_op_U3d_U3d_U3e)(  #172 (line in Coconut source)
            (_coconut_where_nonzero_0(x) and _coconut_where_nonzero_0(y)), (lambda: ((lambda m: conjoin([_coconut_where_divides_0(x, m), _coconut_where_divides_0(y, m)])))(_E.lcm(x, y)))))),  #173 (line in Coconut source)
        _law("lcm2", "lcm(x, y) divides z if x and y do, unless one is zero", [tp,] * 3, lambda x, y, z: ((_coconut_op_U3d_U3d_U3e)(  #175 (line in Coconut source)
            (_coconut_where_nonzero_0(x) and _coconut_where_nonzero_0(y)),  #176 (line in Coconut source)
                (lambda: not _coconut_where_divides_0(x, z) or not _coconut_where_divides_0(y, z) or _coconut_where_divides_0(_E.lcm(x, y), z))))),  #177 (line in Coconut source)
        _law("coprime", "coprime(x, y) if and only if gcd(x, y) divides one, unless y == zero", [tp,] * 2, lambda x, y: ((_coconut_op_U3d_U3d_U3e)(  #180 (line in Coconut source)
            _coconut_where_nonzero_0(y), (lambda: (_coconut_op_U3d_U3d_U3d)(_E.coprime(x, y), _coconut_where_divides_0(_E.gcd(x, y), asTypeOf(one, x)))))))])  #181 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(gcdDomainLaws)  #155 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def euclideanLaws(tp: Values) -> Laws:  #188 (line in Coconut source)
    """
    euclideanLaws :: (Eq a, Euclidean a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #191 (line in Coconut source)
    _coconut_where_divided_0 = lambda name, text, func: (  #202 (line in Coconut source)
        _law(  #203 (line in Coconut source)
            name + ", unless y == zero",  #204 (line in Coconut source)
            text,  #205 (line in Coconut source)
            [tp,] * 2,  #206 (line in Coconut source)
            lambda x, y: (_coconut_op_U3d_U3d_U3e)((not _S.isZero(y)), (lambda: func(x, y)))))  #207 (line in Coconut source)


# From semigroupoids:


    return _coconut_tail_call_of(Laws)("Euclidean", [  #192 (line in Coconut source)
        _coconut_where_divided_0("degree", "rem(x, y) is zero or has a smaller degree than y", lambda x, y: (  #193 (line in Coconut source)
            _S.isZero(_E.rem(x, y)) or _E.degree(_E.rem(x, y)) < _E.degree(y))),  #194 (line in Coconut source)
        _coconut_where_divided_0("quotRem", "x == plus(times(q, y), r), for q and r from quotRem(x, y)", lambda x, y: ((_coconut_op_U3d_U3d_U3d)(  #196 (line in Coconut source)
            x, plus(times(_E.quot(x, y), y), _E.rem(x, y))))),  #197 (line in Coconut source)
        _coconut_where_divided_0("quot", "quot(x, y) == quotRem(x, y)[0]", lambda x, y: (_coconut_op_U3d_U3d_U3d)(_E.quot(x, y), _E.quotRem(x, y)[0])),  #199 (line in Coconut source)
        _coconut_where_divided_0("rem", "rem(x, y) == quotRem(x, y)[1]", lambda x, y: (_coconut_op_U3d_U3d_U3d)(_E.rem(x, y), _E.quotRem(x, y)[1]))])  #200 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(euclideanLaws)  #188 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def applyLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #215 (line in Coconut source)
    """
    applyLaws :: (Apply f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #218 (line in Coconut source)
    _coconut_where_of_ints_0 = _small(_holding(tp, int))  #230 (line in Coconut source)
    _coconut_where_same_0 = _comparing(observe)  #231 (line in Coconut source)
    _coconut_where_funcs_0 = lambda m: fmap(_squaring, m)  #232 (line in Coconut source)


    return _coconut_tail_call_of(Laws)("Apply", [  #219 (line in Coconut source)
        _law("LiftF2 part 1", "liftF2((f, x) => f(x), u, m) == ap(u, m), where u holds functions", [_coconut_where_of_ints_0,] * 2, lambda m, n:  #220 (line in Coconut source)
            (_coconut_where_same_0(liftF2(lambda f, x: f(x), _coconut_where_funcs_0(m), n), ap(_coconut_where_funcs_0(m), n), n))),  #221 (line in Coconut source)
        _law(  #223 (line in Coconut source)
            "Associativity", "ap(ap(fmap(f => g => f .. g, u), v), w) == ap(u, ap(v, w)), where u and v hold functions",  #224 (line in Coconut source)
            [_coconut_where_of_ints_0,] * 3, lambda m, n, w:  #225 (line in Coconut source)
                _coconut_where_same_0(ap(ap(fmap(lambda f: lambda g: _coconut_forward_compose(g, f), _coconut_where_funcs_0(m)), _coconut_where_funcs_0(n)), w), ap(_coconut_where_funcs_0(m), ap(_coconut_where_funcs_0(n), w)), w))])  #226 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyLaws)  #215 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def altLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #235 (line in Coconut source)
    """
    altLaws :: (Alt f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #238 (line in Coconut source)
    _coconut_where_of_ints_1 = _holding(tp, int)  #247 (line in Coconut source)
    _coconut_where_same_1 = _comparing(observe)  #248 (line in Coconut source)


    return _coconut_tail_call_of(Laws)("Alt", [  #239 (line in Coconut source)
        _law("Associativity", "alt(a, alt(b, c)) == alt(alt(a, b), c)", [_coconut_where_of_ints_1,] * 3, lambda a, b, c:  #240 (line in Coconut source)
            (_coconut_where_same_1(alt(a, alt(b, c)), alt(alt(a, b), c), a))),  #241 (line in Coconut source)
        _law("Left Distributivity", "fmap(f, alt(a, b)) == alt(fmap(f, a), fmap(f, b))", [_coconut_where_of_ints_1,] * 2, lambda a, b:  #243 (line in Coconut source)
            (_coconut_where_same_1(fmap(_squaring(1), alt(a, b)), alt(fmap(_squaring(1), a), fmap(_squaring(1), b)), a)))])  #244 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(altLaws)  #235 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def plusLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #251 (line in Coconut source)
    """
    plusLaws :: (Plus f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #254 (line in Coconut source)
    _coconut_where_of_ints_2 = _holding(tp, int)  #259 (line in Coconut source)
    _coconut_where_same_2 = _comparing(observe)  #260 (line in Coconut source)


    return _coconut_tail_call_of(Laws)("Plus", [  #255 (line in Coconut source)
        _law("Left Identity", "alt(empty, m) == m", [_coconut_where_of_ints_2,], lambda m: _coconut_where_same_2(alt(empty, m), m, m)),  #256 (line in Coconut source)
        _law("Right Identity", "alt(m, empty) == m", [_coconut_where_of_ints_2,], lambda m: _coconut_where_same_2(alt(m, empty), m, m))])  #257 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(plusLaws)  #251 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def semigroupoidLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #263 (line in Coconut source)
    """
    semigroupoidLaws :: (Semigroupoid s, forall a b. (Eq, Show, Arbitrary) a b => (Eq, Show, Arbitrary) (s a b)) => proxy s -> Laws
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(Laws)("Semigroupoid", [  #267 (line in Coconut source)
        _law("Associativity", "o(f, o(g, h)) == o(o(f, g), h)", [tp,] * 3, lambda f, g, h: (  #268 (line in Coconut source)
            _comparing(observe)(o(f, o(g, h)), o(o(f, g), h), f))),])  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semigroupoidLaws)  #263 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def commutativeSemigroupoidLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #274 (line in Coconut source)
    """
    commutativeSemigroupoidLaws :: (Semigroupoid s, forall a b. (Eq, Show, Arbitrary) a b => (Eq, Show, Arbitrary) (s a b)) => proxy s -> Laws
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(Laws)("Commutative Semigroupoid", [  #278 (line in Coconut source)
        *semigroupoidLaws(tp, observe).lawsProperties,  #279 (line in Coconut source)
        _law(  #280 (line in Coconut source)
            "Commutative",  #281 (line in Coconut source)
            "o(f, g) == o(g, f)",  #282 (line in Coconut source)
            [tp,] * 2,  #283 (line in Coconut source)
            lambda f, g: _comparing(observe)(o(f, g), o(g, f), f))])  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commutativeSemigroupoidLaws)  #274 (line in Coconut source)


__all__ = [  #289 (line in Coconut source)
    "jsonLaws",  #290 (line in Coconut source)
    "semiringLaws",  #291 (line in Coconut source)
    "ringLaws",  #292 (line in Coconut source)
    "gcdDomainLaws",  #293 (line in Coconut source)
    "euclideanLaws",  #294 (line in Coconut source)
    "applyLaws",  #295 (line in Coconut source)
    "altLaws",  #296 (line in Coconut source)
    "plusLaws",  #297 (line in Coconut source)
    "semigroupoidLaws",  #298 (line in Coconut source)
    "commutativeSemigroupoidLaws",  #299 (line in Coconut source)
    "Laws",  #300 (line in Coconut source)
    "Values",  #301 (line in Coconut source)
    "Linear",  #302 (line in Coconut source)
    "Quadratic",  #303 (line in Coconut source)
    "LinearTwo",  #304 (line in Coconut source)
    "eqLaws",  #305 (line in Coconut source)
    "substitutiveEqLaws",  #306 (line in Coconut source)
    "ordLaws",  #307 (line in Coconut source)
    "semigroupLaws",  #308 (line in Coconut source)
    "commutativeSemigroupLaws",  #309 (line in Coconut source)
    "idempotentSemigroupLaws",  #310 (line in Coconut source)
    "rectangularBandSemigroupLaws",  #311 (line in Coconut source)
    "exponentialSemigroupLaws",  #312 (line in Coconut source)
    "monoidLaws",  #313 (line in Coconut source)
    "commutativeMonoidLaws",  #314 (line in Coconut source)
    "semigroupMonoidLaws",  #315 (line in Coconut source)
    "showLaws",  #316 (line in Coconut source)
    "showReadLaws",  #317 (line in Coconut source)
    "ixLaws",  #318 (line in Coconut source)
    "isListLaws",  #319 (line in Coconut source)
    "enumLaws",  #320 (line in Coconut source)
    "boundedEnumLaws",  #321 (line in Coconut source)
    "numLaws",  #322 (line in Coconut source)
    "integralLaws",  #323 (line in Coconut source)
    "bitsLaws",  #324 (line in Coconut source)
    "functorLaws",  #325 (line in Coconut source)
    "applicativeLaws",  #326 (line in Coconut source)
    "monadLaws",  #327 (line in Coconut source)
    "alternativeLaws",  #328 (line in Coconut source)
    "monadPlusLaws",  #329 (line in Coconut source)
    "monadFailLaws",  #330 (line in Coconut source)
    "monadZipLaws",  #331 (line in Coconut source)
    "contravariantLaws",  #332 (line in Coconut source)
    "foldableLaws",  #333 (line in Coconut source)
    "traversableLaws",  #334 (line in Coconut source)
    "bifunctorLaws",  #335 (line in Coconut source)
    "bifoldableLaws",  #336 (line in Coconut source)
    "bitraversableLaws",  #337 (line in Coconut source)
    "categoryLaws",  #338 (line in Coconut source)
    "commutativeCategoryLaws",  #339 (line in Coconut source)
    "lawsCheck",  #340 (line in Coconut source)
    "lawsCheckOne",  #341 (line in Coconut source)
    "lawsCheckMany",  #342 (line in Coconut source)
    "assertLaws"]  #343 (line in Coconut source)
