#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x913dbd5c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Poly/Orthogonal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Poly.Orthogonal (from the poly package): the classical orthogonal polynomials. Each is an
infinite lazy list of Data.Poly's, from the one whose degree is 0.

    chebyshev1$[3]                          # 4 * X^3 + 0 * X^2 + (-3) * X + 0
    legendre$[:3] |> list                   # with Fractions for coefficients
    jacobi(Fraction(1, 2), 1)$[4]
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
from fractions import Fraction as _Fraction  #11 (line in Coconut source)

from prelude.Data.Poly import Poly  #13 (line in Coconut source)
from prelude.Data.Poly import X  #13 (line in Coconut source)
from prelude.Data.Poly import subst  #13 (line in Coconut source)
from prelude.Data.Poly import toPoly  #13 (line in Coconut source)
from prelude.Data.Poly.Internal import exactly  #14 (line in Coconut source)


if TYPE_CHECKING:  #17 (line in Coconut source)
    _Polys = _coconut.TypeAliasType("_Polys", '_coconut.typing.Iterable[Poly[T.Any]]')  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _Polys = _coconut_type_alias('_Polys', '_coconut.typing.Iterable[Poly[T.Any]]', _coconut.globals())  #17 (line in Coconut source)



def _recurring(  #20 (line in Coconut source)
    first: Poly[T.Any],  #21 (line in Coconut source)
    second: Poly[T.Any],  #22 (line in Coconut source)
    after: _coconut.typing.Callable[[int, Poly[T.Any], Poly[T.Any]], Poly[T.Any]]  #23 (line in Coconut source)
    ) -> _Polys:  #24 (line in Coconut source)
    """The polynomials that come from the two before each of them and the number of the last."""  #25 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((last, after(n, older, last), n + 1)) for [older, last, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #27 (line in Coconut source)
    else:  #26 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #26 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #26 (line in Coconut source)
            if TYPE_CHECKING:  #26 (line in Coconut source)
                _coconut_match_set_name_older = _coconut_sentinel  #26 (line in Coconut source)
                _coconut_match_set_name_last = _coconut_sentinel  #26 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #26 (line in Coconut source)
                older = _coconut_sentinel  #26 (line in Coconut source)
                last = _coconut_sentinel  #26 (line in Coconut source)
                n = _coconut_sentinel  #26 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #26 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #26 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #26 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((older, last, n))', _coconut_match_args, _coconut_match_kwargs)  #26 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #26 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 3)):  #26 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((older, last, n))', _coconut_match_args, _coconut_match_kwargs)  #26 (line in Coconut source)
            _coconut_match_set_name_older = _coconut_match_temp_0[0]  #26 (line in Coconut source)
            _coconut_match_set_name_last = _coconut_match_temp_0[1]  #26 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_0[2]  #26 (line in Coconut source)
            if _coconut_match_kwargs:  #26 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((older, last, n))', _coconut_match_args, _coconut_match_kwargs)  #26 (line in Coconut source)
            older = _coconut_match_set_name_older  #26 (line in Coconut source)
            last = _coconut_match_set_name_last  #26 (line in Coconut source)
            n = _coconut_match_set_name_n  #26 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #26 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((older, last, n))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #26 (line in Coconut source)
            return (last, after(n, older, last), n + 1)  #27 (line in Coconut source)

    return (reiterable)((map)(_coconut.operator.itemgetter((0)),  #28 (line in Coconut source)
        (iterate)(  #26 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((last, after(n, older, last), n + 1)) for [older, last, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), (first, second, 1))))  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_recurring)  #20 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def _exact(x: T.Any) -> T.Any:  #31 (line in Coconut source)
    if (isinstance)(x, int):  #31 (line in Coconut source)
        return _coconut_tail_call_of(_Fraction)(x)  #31 (line in Coconut source)
    return x  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exact)  #31 (line in Coconut source)


_one = toPoly([1,])  #34 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def _shifted_after(n: int, older: Poly[T.Any], last: Poly[T.Any]) -> Poly[T.Any]:  #37 (line in Coconut source)
    return _coconut_tail_call_of(toPoly)((exactly(c, n + 1) for c in ((2 + 4 * n) * X - 1 - 2 * n) * last - n * older))  #38 (line in Coconut source)


#: legendreShifted :: (Eq a, Euclidean a, Ring a) => [Poly v a]
#: -- orthogonal between 0 and 1, with ints for coefficients
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shifted_after)  #37 (line in Coconut source)


legendreShifted: _Polys = _recurring(_one, 2 * X - 1, _shifted_after)  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)

#: legendre :: (Eq a, Field a) => [Poly v a]
#: -- orthogonal between -1 and 1
legendre: _Polys = (  #47 (line in Coconut source)
    (reiterable)(  #50 (line in Coconut source)
    (map)(_coconut_complex_partial(subst, {1: toPoly([_Fraction(1, 2),] * 2)}, 2, ()), legendreShifted)))  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def jacobi(alpha: T.Any, beta: T.Any) -> _Polys:  #54 (line in Coconut source)
    """
    jacobi :: (Eq a, Field a) => a -> a -> [Poly v a]
    -- orthogonal between -1 and 1, weighted by (1 - x) ** alpha * (1 + x) ** beta
    """  #58 (line in Coconut source)
    a = _exact(alpha)  #59 (line in Coconut source)
    b = _exact(beta)  #60 (line in Coconut source)

    def after(m: int, older: Poly[T.Any], last: Poly[T.Any]) -> Poly[T.Any]:  #62 (line in Coconut source)
        n = m + 1  #63 (line in Coconut source)
        both = 2 * n + a + b  #64 (line in Coconut source)
        lead = 2 * n * (n + a + b) * (both - 2)  #65 (line in Coconut source)
        q = (both - 1) / lead  #66 (line in Coconut source)
        return (  #67 (line in Coconut source)
            toPoly([q * (a * a - b * b), q * (both * (both - 2))]) * last  #68 (line in Coconut source)
            - 2 * (n + a - 1) * (n + b - 1) * both / lead * older)  #69 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(after, None, lambda: {"int": lambda: int, "Poly": lambda: Poly, "T": lambda: T})  #62 (line in Coconut source)


    return _coconut_tail_call_of(_recurring)(_one, toPoly([(a - b) / 2, (a + b + 2) / 2]), after)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jacobi)  #54 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def gegenbauer(alpha: T.Any) -> _Polys:  #75 (line in Coconut source)
    """
    gegenbauer :: (Eq a, Field a) => a -> [Poly v a]
    -- jacobi(alpha - 1/2, alpha - 1/2)
    """  #79 (line in Coconut source)
    _coconut_where_half_0 = _exact(alpha) - _Fraction(1, 2)  #81 (line in Coconut source)


    return _coconut_tail_call_of(jacobi)(_coconut_where_half_0, _coconut_where_half_0)  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(gegenbauer)  #75 (line in Coconut source)


def _chebyshev_after(  #84 (line in Coconut source)
    _: int,  #85 (line in Coconut source)
    older: Poly[T.Any],  #86 (line in Coconut source)
    last: Poly[T.Any]  #87 (line in Coconut source)
    ) -> Poly[T.Any]:  #88 (line in Coconut source)
    return 2 * X * last - older  #88 (line in Coconut source)


#: chebyshev1 :: (Eq a, Ring a) => [Poly v a]
#: -- of the first kind
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chebyshev_after)  #84 (line in Coconut source)


chebyshev1: _Polys = _recurring(_one, X, _chebyshev_after)  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)

#: chebyshev2 :: (Eq a, Ring a) => [Poly v a]
#: -- of the second kind
chebyshev2: _Polys = _recurring(_one, 2 * X, _chebyshev_after)  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)

#: hermiteProb :: (Eq a, Ring a) => [Poly v a]
#: -- as probabilists define them
hermiteProb: _Polys = _recurring(_one, X, lambda n, older, last: X * last - n * older)  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)

#: hermitePhys :: (Eq a, Ring a) => [Poly v a]
#: -- as physicists define them
hermitePhys: _Polys = _recurring(  #105 (line in Coconut source)
    _one, 2 * X, lambda n, older, last: 2 * X * last - 2 * n * older)  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def laguerreGen(alpha: T.Any) -> _Polys:  #110 (line in Coconut source)
    """
    laguerreGen :: (Eq a, Field a) => a -> [Poly v a]
    """  #113 (line in Coconut source)
    a = _exact(alpha)  #114 (line in Coconut source)
    return _coconut_tail_call_of(_recurring)(  #115 (line in Coconut source)
        _one,  #116 (line in Coconut source)
        1 + a - X,  #117 (line in Coconut source)
        lambda n, older, last: (  #118 (line in Coconut source)
            toPoly([(2 * n + 1 + a) / (n + 1), _Fraction(-1, n + 1)]) * last  #119 (line in Coconut source)
            - (n + a) / (n + 1) * older))  #120 (line in Coconut source)


#: laguerre :: (Eq a, Field a) => [Poly v a]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(laguerreGen)  #110 (line in Coconut source)


laguerre: _Polys = laguerreGen(0)  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)


__all__ = [  #129 (line in Coconut source)
    "legendre",  #130 (line in Coconut source)
    "legendreShifted",  #131 (line in Coconut source)
    "chebyshev1",  #132 (line in Coconut source)
    "chebyshev2",  #133 (line in Coconut source)
    "hermiteProb",  #134 (line in Coconut source)
    "hermitePhys",  #135 (line in Coconut source)
    "laguerre",  #136 (line in Coconut source)
    "jacobi",  #137 (line in Coconut source)
    "gegenbauer",  #138 (line in Coconut source)
    "laguerreGen"]  #139 (line in Coconut source)
