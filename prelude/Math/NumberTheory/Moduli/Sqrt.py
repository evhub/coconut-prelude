#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3fd80515

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/Moduli/Sqrt.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.Moduli.Sqrt (from arithmoi): square roots by a modulus.

    sqrtsMod(sfactors(60), Mod(1, 60))      # all eight of them
    sqrtsModPrime(-1, nextPrime(10 ** 40))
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




from prelude.Data.Mod import Mod  #9 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Chinese import chinese  #10 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.JacobiSymbol import jacobi  #11 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.JacobiSymbol import JacobiSymbol  #11 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.JacobiSymbol import MinusOne  #11 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.JacobiSymbol import One  #11 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.JacobiSymbol import symbolToNum  #11 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.JacobiSymbol import Zero  #11 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Singleton import SFactors  #19 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import jacobi_int  #20 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import split_off  #20 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import twos  #20 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import Prime  #21 (line in Coconut source)
from prelude.base.types import error  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)


def sqrtsMod(factors: SFactors, x: Mod) -> _coconut.typing.Sequence[Mod]:  #25 (line in Coconut source)
    """
    sqrtsMod :: SFactors Integer m -> Mod m -> [Mod m]
    -- every square root of x, for the factors of its modulus
    """  #29 (line in Coconut source)
    return [Mod(r, x.modulus) for r in sqrtsModFactorisation(x.unMod, factors.unSFactors)]  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sqrtsMod)  #25 (line in Coconut source)


def sqrtsModFactorisation(n: int, factors: _coconut.typing.Sequence[(_coconut.typing.Tuple[Prime[int], int])]) -> _coconut.typing.Sequence[int]:  #33 (line in Coconut source)
    """
    sqrtsModFactorisation :: Integer -> [(Prime Integer, Word)] -> [Integer]
    -- by the modulus with these factors: the roots by each of them, in every combination
    """  #37 (line in Coconut source)

    def both(xs: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int])], ys: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int])]:  #39 (line in Coconut source)
        return [together(x, y) for x in xs for y in ys]  #40 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #39 (line in Coconut source)


    def together(x: (_coconut.typing.Tuple[int, int]), y: (_coconut.typing.Tuple[int, int])) -> (_coconut.typing.Tuple[int, int]):  #43 (line in Coconut source)
        _coconut_case_match_to_0 = chinese(x, y)  #44 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #45 (line in Coconut source)
        if TYPE_CHECKING:  #45 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #45 (line in Coconut source)
            _coconut_match_set_name_m = _coconut.unmatched  #45 (line in Coconut source)
            r = _coconut.unmatched  #45 (line in Coconut source)
            m = _coconut.unmatched  #45 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #45 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #45 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #45 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #45 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #45 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_1[0]  #45 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_1[1]  #45 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #45 (line in Coconut source)
        if _coconut_case_match_check_0:  #45 (line in Coconut source)
            r = _coconut_match_set_name_r  #45 (line in Coconut source)
            m = _coconut_match_set_name_m  #45 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #45 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((r, m))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #45 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #45 (line in Coconut source)
            return r % m, m  #46 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #47 (line in Coconut source)
            error("sqrtsModFactorisation: the factors aren't distinct")  #48 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(together, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #43 (line in Coconut source)


    roots = [  #50 (line in Coconut source)
        [(r, p.unPrime**k) for r in sqrtsModPrimePower(n, p, k)] for p, k in factors]  #51 (line in Coconut source)
    return [r for r, _ in reduce(both, roots)] if roots else [0,]  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sqrtsModFactorisation)  #33 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def sqrtsModPrimePower(n: int, prime: Prime[int], k: int) -> _coconut.typing.Sequence[int]:  #56 (line in Coconut source)
    """
    sqrtsModPrimePower :: Integer -> Prime Integer -> Word -> [Integer]
    -- by the modulus prime ** k
    """  #60 (line in Coconut source)
    if k == 1:  #61 (line in Coconut source)
        return _coconut_tail_call_of(sqrtsModPrime)(n, prime)  #62 (line in Coconut source)
    p = prime.unPrime  #63 (line in Coconut source)
    m = p**k  #64 (line in Coconut source)
    if n % m == 0:  #65 (line in Coconut source)
        return range(0, m, p**((k + 1) // 2))  #66 (line in Coconut source)
    # the power of p in n has to be a square, and so does what's left of it
    twice, unit = split_off(p, n % m)  #68 (line in Coconut source)
    if twice % 2:  #69 (line in Coconut source)
        return []  #70 (line in Coconut source)
    half = twice // 2  #71 (line in Coconut source)
    left = k - twice  #72 (line in Coconut source)
    root = _sqrt_of_unit_2(unit, left) if p == 2 else _sqrt_of_unit(unit, p, left)  #73 (line in Coconut source)
    if root is None:  #74 (line in Coconut source)
        return []  #75 (line in Coconut source)
    r = root * p**half  #76 (line in Coconut source)
    t = max(k - half - 1 if p == 2 else k - half, (k + 1) // 2)  #77 (line in Coconut source)

    def every(start: int) -> _coconut.typing.Sequence[int]:  #79 (line in Coconut source)
        return [*range(start, m, p**t), *range(start % p**t, start, p**t)]  #80 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(every, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut})  #79 (line in Coconut source)


    if p == 2 and half + 1 == t:  #83 (line in Coconut source)
        return _coconut_tail_call_of(every)(r)  #83 (line in Coconut source)
    return [*every(r), *every(m - r)]  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sqrtsModPrimePower)  #56 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    def sqrtsModPrime(n: int, prime: Prime[int]) -> _coconut.typing.Sequence[int]:  #86 (line in Coconut source)
        """
    sqrtsModPrime :: Integer -> Prime Integer -> [Integer]
    -- by a prime modulus, for which there are up to two
    """  #86 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #86 (line in Coconut source)
            if _coconut.isinstance(prime, _coconut.unhandled_data_type(Prime, 1)[0] or Prime):  #86 (line in Coconut source)
                pass  #86 (line in Coconut source)
            else:  #86 (line in Coconut source)
                _coconut.match_must_be_total(prime)  #86 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        if _coconut.isinstance(prime, Prime) and _coconut.bool():  #92 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Prime)(prime))[0]  #92 (line in Coconut source)
            assert _coconut_case_item_0 == 2  #92 (line in Coconut source)
            return [n % 2,]  #92 (line in Coconut source)
        if _coconut.isinstance(prime, Prime):  #93 (line in Coconut source)
            p = _coconut.data_fields_tuple(_coconut.fields_of(Prime)(prime))[0]  #93 (line in Coconut source)
            _coconut_case_match_to_1 = jacobi_int(n, p)  #94 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #95 (line in Coconut source)
            if _coconut_case_match_to_1 == 1:  #95 (line in Coconut source)
                _coconut_case_match_check_1 = True  #95 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #95 (line in Coconut source)
                r = _sqrt_mod(n % p, p)  #96 (line in Coconut source)
                return [r, p - r]  #97 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #98 (line in Coconut source)
                if TYPE_CHECKING:  #98 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #98 (line in Coconut source)
                if _coconut_case_match_to_1 == 0:  #98 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #98 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #98 (line in Coconut source)
                    return [0,]  #99 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #100 (line in Coconut source)
                return []  #101 (line in Coconut source)



            return None  #93 (line in Coconut source)
        raise _coconut.NotImplementedError  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    @_coconut_match_params('2 n, prime', {"n": 'int', "prime": 'Prime[int]', "return": '_coconut.typing.Sequence[int]'})  #86 (line in Coconut source)
    def sqrtsModPrime(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
        """
    sqrtsModPrime :: Integer -> Prime Integer -> [Integer]
    -- by a prime modulus, for which there are up to two
    """  #86 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        if not TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_sentinel  #86 (line in Coconut source)
        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if not TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Prime if TYPE_CHECKING or _coconut_type(Prime) is _coconut_type else _coconut_checkable(Prime))) if _coconut_match_args_len == 2 else False  #92 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #92 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[0]  #92 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #92 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_3, Prime if TYPE_CHECKING or _coconut_type(Prime) is _coconut_type else _coconut_checkable(Prime))):  #92 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_3, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
                        if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_2[0] == 2):  #92 (line in Coconut source)
                            if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                _coconut_match_check_0 = True  #92 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #92 (line in Coconut source)
                            _coconut_match_check_0 = None  #92 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, Prime, 'Prime', 1, ())  #92 (line in Coconut source)
                if _coconut_match_check_0:  #92 (line in Coconut source)
                    n = _coconut_match_set_name_n  #92 (line in Coconut source)

                    return [n % 2,]  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #93 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[0]  #93 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #93 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Prime if TYPE_CHECKING or _coconut_type(Prime) is _coconut_type else _coconut_checkable(Prime))):  #93 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Prime, 'Prime', 1) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #93 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #93 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_5[0]  #93 (line in Coconut source)
                            if not _coconut_match_kwargs:  #93 (line in Coconut source)
                                _coconut_match_check_0 = True  #93 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #93 (line in Coconut source)
                            _coconut_match_check_0 = None  #93 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Prime, 'Prime', 1, ())  #93 (line in Coconut source)
                if _coconut_match_check_0:  #93 (line in Coconut source)
                    n = _coconut_match_set_name_n  #93 (line in Coconut source)
                    p = _coconut_match_set_name_p  #93 (line in Coconut source)

                    _coconut_case_match_to_1 = jacobi_int(n, p)  #94 (line in Coconut source)
                    _coconut_case_match_check_1 = False  # type: _coconut.bool  #95 (line in Coconut source)
                    if TYPE_CHECKING:  #95 (line in Coconut source)
                        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #95 (line in Coconut source)
                    if _coconut_case_match_to_1 == 1:  #95 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #95 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #95 (line in Coconut source)
                        r = _sqrt_mod(n % p, p)  #96 (line in Coconut source)
                        return [r, p - r]  #97 (line in Coconut source)
                    if _coconut_case_match_check_1 is False:  #98 (line in Coconut source)
                        if TYPE_CHECKING:  #98 (line in Coconut source)
                            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #98 (line in Coconut source)
                        if _coconut_case_match_to_1 == 0:  #98 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #98 (line in Coconut source)
                        if _coconut_case_match_check_1 is True:  #98 (line in Coconut source)
                            return [0,]  #99 (line in Coconut source)
                    if _coconut_case_match_check_1 is False:  #100 (line in Coconut source)
                        return []  #101 (line in Coconut source)



        if not _coconut_match_check_0:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sqrtsModPrime', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #86 (line in Coconut source)




@_coconut_tco  #104 (line in Coconut source)
def _sqrt_mod(n: int, p: int) -> int:  #104 (line in Coconut source)
    """A square root of n by an odd prime, if it has one."""  #105 (line in Coconut source)
    if p % 4 == 3:  #106 (line in Coconut source)
        return pow(n, (p + 1) // 4, p)  #107 (line in Coconut source)
    if n == p - 1:  #108 (line in Coconut source)
        powers = map(lambda b: pow(b, (p - 1) // 4, p), count(2))  #109 (line in Coconut source)
        return next((r for r in powers if r not in (1, p - 1)))  #110 (line in Coconut source)
    k, q = twos(p - 1)  #111 (line in Coconut source)
    other = (  #112 (line in Coconut source)
        2 if p % 8 in (3, 5) else next((b for b in count(3, 2) if jacobi_int(b, p) == -1)))  #113 (line in Coconut source)
    return _coconut_tail_call_of(_tonelli_shanks)(p, pow(n, (q + 1) // 2, p), pow(n, q, p), pow(other, q, p), k)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sqrt_mod)  #104 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _tonelli_shanks(p: int, r: int, t: int, c: int, m: int) -> int:  #118 (line in Coconut source)
    """r ** 2 == n * t all along, where the order of t is a smaller power of 2 each time."""  #119 (line in Coconut source)
    if t == 1:  #120 (line in Coconut source)
        return r  #121 (line in Coconut source)
    period = next((i for i, x in enumerate(iterate(lambda x: x * x % p, t)) if x == 1))  #122 (line in Coconut source)
    b = pow(c, 1 << (m - 1 - period), p)  #123 (line in Coconut source)
    square = b * b % p  #124 (line in Coconut source)
    return _coconut_tail_call_of(_tonelli_shanks)(p, r * b % p, t * square % p, square, period)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tonelli_shanks)  #118 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _sqrt_of_unit(n: int, p: int, k: int) -> _coconut.typing.Optional[int]:  #128 (line in Coconut source)
    """A square root of n by the modulus p ** k, which an odd p doesn't divide, by Hensel's lemma."""  #129 (line in Coconut source)
    if jacobi_int(n, p) != 1:  #130 (line in Coconut source)
        return None  #131 (line in Coconut source)
    m = p**k  #132 (line in Coconut source)
    return _coconut_tail_call_of(_lift)(n, _sqrt_mod(n % p, p), p, m)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sqrt_of_unit)  #128 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def _lift(n: int, r: int, known: int, m: int) -> int:  #136 (line in Coconut source)
    """A root by the modulus m, from an r that's one by the modulus known."""  #137 (line in Coconut source)
    while True:  #136 (line in Coconut source)
        if known >= m:  #138 (line in Coconut source)
            return r  #139 (line in Coconut source)
        more = min(known * known, m)  #140 (line in Coconut source)
        try:  #141 (line in Coconut source)
            _coconut_tre_check_0 = _lift is _coconut_recursive_func_0  #141 (line in Coconut source)
        except _coconut.NameError:  #141 (line in Coconut source)
            _coconut_tre_check_0 = False  #141 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #141 (line in Coconut source)
            (n, r, known, m,) = (n, (r - (r * r - n) * pow(2 * r, -1, more)) % more, more, m,)  #141 (line in Coconut source)
            continue  #141 (line in Coconut source)
        else:  #141 (line in Coconut source)
            return _coconut_tail_call_of(_lift)(n, (r - (r * r - n) * pow(2 * r, -1, more)) % more, more, m)  #141 (line in Coconut source)
        return None  #136 (line in Coconut source)


_coconut_recursive_func_0 = _lift  #136 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lift)  #136 (line in Coconut source)


def _sqrt_of_unit_2(n: int, k: int) -> _coconut.typing.Optional[int]:  #144 (line in Coconut source)
    """A square root of an odd n by the modulus 2 ** k."""  #145 (line in Coconut source)
    if n % min(8, 1 << k) != 1:  #146 (line in Coconut source)
        return None  #147 (line in Coconut source)

    def improve(r: int, i: int) -> int:  #149 (line in Coconut source)
        """A root by 2 ** (i + 1), from one by 2 ** i."""  #150 (line in Coconut source)
        return r + (1 << (i - 1)) if (r * r - n) >> i & 1 else r  #151 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(improve, None, lambda: {"int": lambda: int})  #149 (line in Coconut source)


    return reduce(improve, range(3, k), 1)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sqrt_of_unit_2)  #144 (line in Coconut source)


__all__ = [  #156 (line in Coconut source)
    "sqrtsMod",  #157 (line in Coconut source)
    "sqrtsModFactorisation",  #158 (line in Coconut source)
    "sqrtsModPrimePower",  #159 (line in Coconut source)
    "sqrtsModPrime",  #160 (line in Coconut source)
    "JacobiSymbol",  #161 (line in Coconut source)
    "MinusOne",  #162 (line in Coconut source)
    "Zero",  #163 (line in Coconut source)
    "One",  #164 (line in Coconut source)
    "jacobi",  #165 (line in Coconut source)
    "symbolToNum"]  #166 (line in Coconut source)
