#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x972f2f51

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/Moduli/Equations.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.Moduli.Equations (from arithmoi): linear and quadratic equations by a modulus.

    solveLinear(Mod(6, 10), Mod(4, 10))         # 6x + 4 == 0: 1 and 6
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



from math import gcd as _gcd  #7 (line in Coconut source)

from prelude.Data.Mod import Mod  #9 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Singleton import SFactors  #10 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Sqrt import sqrtsModPrime  #11 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Chinese import chinese  #12 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import Prime  #13 (line in Coconut source)
from prelude.base.types import error  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)


def solveLinear(a: Mod, b: Mod) -> _coconut.typing.Sequence[Mod]:  #17 (line in Coconut source)
    """
    solveLinear :: KnownNat m => Mod m -> Mod m -> [Mod m]
    -- every x with a*x + b == 0
    """  #21 (line in Coconut source)
    return [Mod(x, a.modulus) for x in solve_linear(a.modulus, a.unMod, b.unMod)]  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(solveLinear)  #17 (line in Coconut source)


def solve_linear(m: int, a: int, b: int) -> _coconut.typing.Sequence[int]:  #25 (line in Coconut source)
    common = _gcd(m, a, b)  #26 (line in Coconut source)
    rest = m // common  #27 (line in Coconut source)
    if _gcd(a // common, rest) != 1:  #28 (line in Coconut source)
        return []  #29 (line in Coconut source)
    x = -(b // common) * pow(a // common, -1, rest) % rest  #30 (line in Coconut source)
    return range(x, m, rest)  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(solve_linear)  #25 (line in Coconut source)


def solveQuadratic(factors: SFactors, a: Mod, b: Mod, c: Mod) -> _coconut.typing.Sequence[Mod]:  #34 (line in Coconut source)
    """
    solveQuadratic :: SFactors Integer m -> Mod m -> Mod m -> Mod m -> [Mod m]
    -- every x with a*x**2 + b*x + c == 0, for the factors of the modulus
    """  #38 (line in Coconut source)

    def both(  #40 (line in Coconut source)
        xs: (_coconut.typing.Tuple[_coconut.typing.Sequence[int], int]),  #41 (line in Coconut source)
        ys: (_coconut.typing.Tuple[_coconut.typing.Sequence[int], int])) -> (  #42 (line in Coconut source)
        _coconut.typing.Tuple[_coconut.typing.Sequence[int], int]):  #43 (line in Coconut source)
        return ([together((x, xs[1]), (y, ys[1])) for x in xs[0] for y in ys[0]],  #44 (line in Coconut source)
            xs[1] * ys[1])  #45 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #40 (line in Coconut source)


    def together(x: (_coconut.typing.Tuple[int, int]), y: (_coconut.typing.Tuple[int, int])) -> int:  #48 (line in Coconut source)
        _coconut_case_match_to_0 = chinese(x, y)  #49 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
        if TYPE_CHECKING:  #50 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #50 (line in Coconut source)
            r = _coconut.unmatched  #50 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #50 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #50 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #50 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #50 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_1[0]  #50 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #50 (line in Coconut source)
        if _coconut_case_match_check_0:  #50 (line in Coconut source)
            r = _coconut_match_set_name_r  #50 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #50 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((r, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #50 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #50 (line in Coconut source)
            return r  #51 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #52 (line in Coconut source)
            error("solveQuadratic: the factors aren't distinct")  #53 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(together, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #48 (line in Coconut source)


    solutions = [  #55 (line in Coconut source)
        (_solve_prime_power(a.unMod, b.unMod, c.unMod, p, k), p.unPrime**k)  #56 (line in Coconut source)
        for p, k in factors.unSFactors]  #57 (line in Coconut source)
    return [Mod(x, a.modulus) for x in reduce(both, solutions, ([0,], 1))[0]]  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(solveQuadratic)  #34 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _solve_prime_power(a: int, b: int, c: int, prime: Prime[int], k: int) -> _coconut.typing.Sequence[int]:  #62 (line in Coconut source)
    """By the modulus prime ** k, from the solutions for one less, by Hensel's lemma."""  #63 (line in Coconut source)
    if k == 1:  #64 (line in Coconut source)
        return _coconut_tail_call_of(_solve_prime)(a, b, c, prime)  #65 (line in Coconut source)
    p = prime.unPrime  #66 (line in Coconut source)
    m = p**k  #67 (line in Coconut source)

    def lift_root(r: int) -> _coconut.typing.Sequence[int]:  #69 (line in Coconut source)
        value = (a * r * r + b * r + c) % m  #70 (line in Coconut source)
        slope = 2 * a * r + b  #71 (line in Coconut source)
        if slope % p:  #72 (line in Coconut source)
            return [(r - value * pow(slope, -1, m)) % m,]  #73 (line in Coconut source)
        return [] if value else [r + m // p * i for i in range(p)]  #74 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift_root, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut})  #69 (line in Coconut source)


    return [x for r in _solve_prime_power(a, b, c, prime, k - 1) for x in lift_root(r)]  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_solve_prime_power)  #62 (line in Coconut source)


if TYPE_CHECKING:  #79 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    def _solve_prime(a: int, b: int, c: int, prime: Prime[int]) -> _coconut.typing.Sequence[int]:  #79 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        if _coconut.isinstance(prime, Prime) and _coconut.bool():  #81 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Prime)(prime))[0]  #81 (line in Coconut source)
            assert _coconut_case_item_0 == 2  #81 (line in Coconut source)
            return [x for x in (0, 1) if (a * x + b * x + c) % 2 == 0]  #81 (line in Coconut source)
        if _coconut.isinstance(prime, Prime):  #82 (line in Coconut source)
            _coconut_case_p_0 = _coconut.data_fields_tuple(_coconut.fields_of(Prime)(prime))[0]  #82 (line in Coconut source)
            if a % _coconut_case_p_0 == 0:  #82 (line in Coconut source)
                return solve_linear(_coconut_case_p_0, b % _coconut_case_p_0, c % _coconut_case_p_0)  #82 (line in Coconut source)
        _coconut_case_p_1 = prime.unPrime  #84 (line in Coconut source)
        half = pow(2 * a, -1, _coconut_case_p_1)  #85 (line in Coconut source)
        return [(r - b) * half % _coconut_case_p_1 for r in sqrtsModPrime(b * b - 4 * a * c, prime)]  #86 (line in Coconut source)


else:  #79 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    @_coconut_match_params('0 a, b, c, prime', {"a": 'int', "b": 'int', "c": 'int', "prime": 'Prime[int]', "return": '_coconut.typing.Sequence[int]'})  #79 (line in Coconut source)
    def _solve_prime(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
        if not TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_sentinel  #79 (line in Coconut source)
        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if not TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[3], Prime if TYPE_CHECKING or _coconut_type(Prime) is _coconut_type else _coconut_checkable(Prime))) if _coconut_match_args_len == 4 else False  #81 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #81 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("a" not in _coconut_match_kwargs) and ("b" not in _coconut_match_kwargs) and ("c" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_args[0]  #81 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_args[1]  #81 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_args[2]  #81 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[3]  #81 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_3, Prime if TYPE_CHECKING or _coconut_type(Prime) is _coconut_type else _coconut_checkable(Prime))):  #81 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_3, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                        if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_2[0] == 2):  #81 (line in Coconut source)
                            if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                _coconut_match_check_0 = True  #81 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #81 (line in Coconut source)
                            _coconut_match_check_0 = None  #81 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, Prime, 'Prime', 1, ())  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    a = _coconut_match_set_name_a  #81 (line in Coconut source)
                    b = _coconut_match_set_name_b  #81 (line in Coconut source)
                    c = _coconut_match_set_name_c  #81 (line in Coconut source)

                    return [x for x in (0, 1) if (a * x + b * x + c) % 2 == 0]  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #82 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("a" not in _coconut_match_kwargs) and ("b" not in _coconut_match_kwargs) and ("c" not in _coconut_match_kwargs):  #82 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_args[0]  #82 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_args[1]  #82 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_args[2]  #82 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[3]  #82 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Prime if TYPE_CHECKING or _coconut_type(Prime) is _coconut_type else _coconut_checkable(Prime))):  #82 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Prime, 'Prime', 1) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #82 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #82 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_5[0]  #82 (line in Coconut source)
                            if not _coconut_match_kwargs:  #82 (line in Coconut source)
                                _coconut_match_check_0 = True  #82 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #82 (line in Coconut source)
                            _coconut_match_check_0 = None  #82 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Prime, 'Prime', 1, ())  #82 (line in Coconut source)
                if _coconut_match_check_0:  #82 (line in Coconut source)
                    a = _coconut_match_set_name_a  #82 (line in Coconut source)
                    b = _coconut_match_set_name_b  #82 (line in Coconut source)
                    c = _coconut_match_set_name_c  #82 (line in Coconut source)
                    p = _coconut_match_set_name_p  #82 (line in Coconut source)
                    if a % p == 0:  #82 (line in Coconut source)

                        return _coconut_tail_call_of(solve_linear)(p, b % p, c % p)  #82 (line in Coconut source)
                    else:  #82 (line in Coconut source)
                        _coconut_match_check_0 = False  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("prime" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #83 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #83 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("c")  #83 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("prime")  #83 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_6  #83 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_7  #83 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_8  #83 (line in Coconut source)
                _coconut_match_set_name_prime = _coconut_match_temp_9  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                a = _coconut_match_set_name_a  #83 (line in Coconut source)
                b = _coconut_match_set_name_b  #83 (line in Coconut source)
                c = _coconut_match_set_name_c  #83 (line in Coconut source)
                prime = _coconut_match_set_name_prime  #83 (line in Coconut source)

                p = prime.unPrime  #84 (line in Coconut source)
                half = pow(2 * a, -1, p)  #85 (line in Coconut source)
                return [(r - b) * half % p for r in sqrtsModPrime(b * b - 4 * a * c, prime)]  #86 (line in Coconut source)



        if not _coconut_match_check_0:  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _solve_prime', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #79 (line in Coconut source)




__all__ = [  #89 (line in Coconut source)
    "solveLinear",  #90 (line in Coconut source)
    "solveQuadratic"]  #91 (line in Coconut source)
