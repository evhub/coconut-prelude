#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc1ccf642

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/Primes/Testing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.Primes.Testing (from arithmoi): tests of whether an int is prime.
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



from math import isqrt as _isqrt  #5 (line in Coconut source)

from prelude.base.types import error  #7 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import is_lucas_pseudoprime  #8 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import is_prime  #8 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import is_proved_prime  #8 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import is_strong_pseudoprime  #8 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import primes_from  #8 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import SMALL_PRIMES  #8 (line in Coconut source)


@_coconut_tco  #18 (line in Coconut source)
def isPrime(n: int) -> bool:  #18 (line in Coconut source)
    """
    isPrime :: Integer -> Bool
    -- the Baillie-PSW test, after trying small factors: always right about ints with up to 64
    --  bits, and no larger one is known that it's wrong about. (Unlike Primes' isPrime, this
    --  gives a bool.)
    """  #24 (line in Coconut source)
    return _coconut_tail_call_of(is_prime)(abs(n))  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrime)  #18 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def isCertifiedPrime(n: int) -> bool:  #28 (line in Coconut source)
    """
    isCertifiedPrime :: Integer -> Bool
    -- with a proof: Miller and Rabin's test with enough bases to be certain for up to 24 digits,
    --  and Pocklington's theorem for more, for which much of n - 1 has to be factored
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(is_proved_prime)(abs(n))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isCertifiedPrime)  #28 (line in Coconut source)


def isFermatPP(n: int, b: int) -> bool:  #37 (line in Coconut source)
    """
    isFermatPP :: Integer -> Integer -> Bool
    -- whether b ** (n - 1) is 1 by the modulus n, as it is if n is a prime that doesn't divide b
    """  #41 (line in Coconut source)
    return pow(b, n - 1, n) == 1 % n  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isFermatPP)  #37 (line in Coconut source)


if TYPE_CHECKING:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def isStrongFermatPP(n: int, b: int) -> bool:  #45 (line in Coconut source)
        """
    isStrongFermatPP :: Integer -> Integer -> Bool
    -- isStrongFermatPP(n, b) is Miller and Rabin's test of n with the base b
    """  #45 (line in Coconut source)

        if n < 0:  #51 (line in Coconut source)
            return error("isStrongFermatPP: negative argument")  #51 (line in Coconut source)
        if n < 3:  #52 (line in Coconut source)
            return n == 2  #52 (line in Coconut source)
        if n % 2 == 0:  #53 (line in Coconut source)
            return False  #53 (line in Coconut source)
        return is_strong_pseudoprime(n, b)  #54 (line in Coconut source)


else:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    @_coconut_match_params('0 n, b', {"n": 'int', "b": 'int', "return": 'bool'})  #45 (line in Coconut source)
    def isStrongFermatPP(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)
        """
    isStrongFermatPP :: Integer -> Integer -> Bool
    -- isStrongFermatPP(n, b) is Miller and Rabin's test of n with the base b
    """  #45 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #45 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #51 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                n = _coconut_match_set_name_n  #51 (line in Coconut source)
                if n < 0:  #51 (line in Coconut source)

                    return _coconut_tail_call_of(error)("isStrongFermatPP: negative argument")  #51 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut_match_check_0 = False  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #52 (line in Coconut source)
                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                    _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                n = _coconut_match_set_name_n  #52 (line in Coconut source)
                if n < 3:  #52 (line in Coconut source)

                    return n == 2  #52 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut_match_check_0 = False  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #53 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #53 (line in Coconut source)
                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                    _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                n = _coconut_match_set_name_n  #53 (line in Coconut source)
                if n % 2 == 0:  #53 (line in Coconut source)

                    return False  #53 (line in Coconut source)
                else:  #53 (line in Coconut source)
                    _coconut_match_check_0 = False  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #54 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #54 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_0  #54 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_1  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                n = _coconut_match_set_name_n  #54 (line in Coconut source)
                b = _coconut_match_set_name_b  #54 (line in Coconut source)

                return _coconut_tail_call_of(is_strong_pseudoprime)(n, b)  #54 (line in Coconut source)



        if _coconut_match_check_0 is False:  #45 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isStrongFermatPP', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)




@_coconut_tco  #57 (line in Coconut source)
def bailliePSW(n: int) -> bool:  #57 (line in Coconut source)
    """
    bailliePSW :: Integer -> Bool
    -- a strong Fermat test with the base 2, and then a strong Lucas test
    """  #61 (line in Coconut source)
    if TYPE_CHECKING:  #62 (line in Coconut source)
        return isStrongFermatPP(n, 2) and (n == 2 or is_lucas_pseudoprime(n))  #62 (line in Coconut source)
    else:  #62 (line in Coconut source)
        _coconut_tail_operand_0 = isStrongFermatPP(n, 2)  #62 (line in Coconut source)
        if not _coconut_tail_operand_0:  #62 (line in Coconut source)
            return _coconut_tail_operand_0  #62 (line in Coconut source)
        _coconut_tail_operand_0 = n == 2  #62 (line in Coconut source)
        if _coconut_tail_operand_0:  #62 (line in Coconut source)
            return _coconut_tail_operand_0  #62 (line in Coconut source)
        return _coconut_tail_call_of(is_lucas_pseudoprime)(n)  #62 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(bailliePSW)  #57 (line in Coconut source)


if TYPE_CHECKING:  #65 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def millerRabinV(k: int, n: int) -> bool:  #65 (line in Coconut source)
        """
    millerRabinV :: Int -> Integer -> Bool
    -- tries small factors, and then Miller and Rabin's test with the first k primes as bases
    """  #65 (line in Coconut source)

        if n < 0:  #71 (line in Coconut source)
            return millerRabinV(k, -n)  #71 (line in Coconut source)
        if n <= SMALL_PRIMES[-1]**2:  #72 (line in Coconut source)
            return is_prime(n)  #72 (line in Coconut source)
        return all((n % p for p in SMALL_PRIMES)) and all(  #73 (line in Coconut source)
            (isStrongFermatPP(n, p) for p in SMALL_PRIMES[:k]))  #74 (line in Coconut source)


else:  #65 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    @_coconut_match_params('0 k, n', {"k": 'int', "n": 'int', "return": 'bool'})  #65 (line in Coconut source)
    def millerRabinV(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #65 (line in Coconut source)
        """
    millerRabinV :: Int -> Integer -> Bool
    -- tries small factors, and then Miller and Rabin's test with the first k primes as bases
    """  #65 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #65 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #65 (line in Coconut source)
        while True:  #65 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #65 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #65 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #65 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #65 (line in Coconut source)
            if not _coconut_match_check_1:  #71 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #71 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #71 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_2  #71 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_3  #71 (line in Coconut source)
                    if not _coconut_match_kwargs:  #71 (line in Coconut source)
                        _coconut_match_check_1 = True  #71 (line in Coconut source)
                if _coconut_match_check_1:  #71 (line in Coconut source)
                    k = _coconut_match_set_name_k  #71 (line in Coconut source)
                    n = _coconut_match_set_name_n  #71 (line in Coconut source)
                    if n < 0:  #71 (line in Coconut source)

                        try:  #71 (line in Coconut source)
                            _coconut_tre_check_0 = millerRabinV is _coconut_recursive_func_0  #71 (line in Coconut source)
                        except _coconut.NameError:  #71 (line in Coconut source)
                            _coconut_tre_check_0 = False  #71 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #71 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(k, -n)  #71 (line in Coconut source)
                            continue  #71 (line in Coconut source)
                        else:  #71 (line in Coconut source)
                            return _coconut_tail_call_of(millerRabinV)(k, -n)  #71 (line in Coconut source)

                    else:  #71 (line in Coconut source)
                        _coconut_match_check_1 = False  #71 (line in Coconut source)

            if not _coconut_match_check_1:  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #72 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_4  #72 (line in Coconut source)
                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                        _coconut_match_check_1 = True  #72 (line in Coconut source)
                if _coconut_match_check_1:  #72 (line in Coconut source)
                    n = _coconut_match_set_name_n  #72 (line in Coconut source)
                    if n <= SMALL_PRIMES[-1]**2:  #72 (line in Coconut source)

                        return _coconut_tail_call_of(is_prime)(n)  #72 (line in Coconut source)
                    else:  #72 (line in Coconut source)
                        _coconut_match_check_1 = False  #72 (line in Coconut source)

            if not _coconut_match_check_1:  #73 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #73 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #73 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #73 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_5  #73 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_6  #73 (line in Coconut source)
                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                        _coconut_match_check_1 = True  #73 (line in Coconut source)
                if _coconut_match_check_1:  #73 (line in Coconut source)
                    k = _coconut_match_set_name_k  #73 (line in Coconut source)
                    n = _coconut_match_set_name_n  #73 (line in Coconut source)

                    return all((n % p for p in SMALL_PRIMES)) and all(  #73 (line in Coconut source)
                        (isStrongFermatPP(n, p) for p in SMALL_PRIMES[:k]))  #74 (line in Coconut source)



            if _coconut_match_check_1 is False:  #65 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def millerRabinV', _coconut_match_args, _coconut_match_kwargs)  #65 (line in Coconut source)
            return None  #65 (line in Coconut source)

    _coconut_recursive_func_0 = millerRabinV  #65 (line in Coconut source)



if TYPE_CHECKING:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def trialDivisionPrimeTo(bound: int, n: int) -> bool:  #78 (line in Coconut source)
        """
    trialDivisionPrimeTo :: Integer -> Integer -> Bool
    -- trialDivisionPrimeTo(bound, n) is whether no prime up to the bound divides n, other than n
    """  #78 (line in Coconut source)

        if n < 0:  #84 (line in Coconut source)
            return trialDivisionPrimeTo(bound, -n)  #84 (line in Coconut source)
        if n < 2:  #85 (line in Coconut source)
            return False  #85 (line in Coconut source)
        return (  #86 (line in Coconut source)
            (all)((map)(_coconut_left_section(_coconut.operator.mod, n), (takewhile)(_coconut_complex_partial(_coconut.operator.le, {1: min(bound, _isqrt(n))}, 2, ()), primes_from(2)))))  #87 (line in Coconut source)


else:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('0 bound, n', {"bound": 'int', "n": 'int', "return": 'bool'})  #78 (line in Coconut source)
    def trialDivisionPrimeTo(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        """
    trialDivisionPrimeTo :: Integer -> Integer -> Bool
    -- trialDivisionPrimeTo(bound, n) is whether no prime up to the bound divides n, other than n
    """  #78 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #78 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #78 (line in Coconut source)
        while True:  #78 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #78 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #78 (line in Coconut source)
            if not _coconut_match_check_2:  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("bound" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("bound")  #84 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #84 (line in Coconut source)
                    _coconut_match_set_name_bound = _coconut_match_temp_7  #84 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_8  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_2 = True  #84 (line in Coconut source)
                if _coconut_match_check_2:  #84 (line in Coconut source)
                    bound = _coconut_match_set_name_bound  #84 (line in Coconut source)
                    n = _coconut_match_set_name_n  #84 (line in Coconut source)
                    if n < 0:  #84 (line in Coconut source)

                        try:  #84 (line in Coconut source)
                            _coconut_tre_check_0 = trialDivisionPrimeTo is _coconut_recursive_func_1  #84 (line in Coconut source)
                        except _coconut.NameError:  #84 (line in Coconut source)
                            _coconut_tre_check_0 = False  #84 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #84 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(bound, -n)  #84 (line in Coconut source)
                            continue  #84 (line in Coconut source)
                        else:  #84 (line in Coconut source)
                            return _coconut_tail_call_of(trialDivisionPrimeTo)(bound, -n)  #84 (line in Coconut source)

                    else:  #84 (line in Coconut source)
                        _coconut_match_check_2 = False  #84 (line in Coconut source)

            if not _coconut_match_check_2:  #85 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #85 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_9  #85 (line in Coconut source)
                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                        _coconut_match_check_2 = True  #85 (line in Coconut source)
                if _coconut_match_check_2:  #85 (line in Coconut source)
                    n = _coconut_match_set_name_n  #85 (line in Coconut source)
                    if n < 2:  #85 (line in Coconut source)

                        return False  #85 (line in Coconut source)
                    else:  #85 (line in Coconut source)
                        _coconut_match_check_2 = False  #85 (line in Coconut source)

            if not _coconut_match_check_2:  #86 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("bound" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("bound")  #86 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #86 (line in Coconut source)
                    _coconut_match_set_name_bound = _coconut_match_temp_10  #86 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_11  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_2 = True  #86 (line in Coconut source)
                if _coconut_match_check_2:  #86 (line in Coconut source)
                    bound = _coconut_match_set_name_bound  #86 (line in Coconut source)
                    n = _coconut_match_set_name_n  #86 (line in Coconut source)

                    return ((all)((map)(_coconut_left_section(_coconut.operator.mod, n), (takewhile)(_coconut_complex_partial(_coconut.operator.le, {1: min(bound, _isqrt(n))}, 2, ()), primes_from(2)))))  #87 (line in Coconut source)



            if _coconut_match_check_2 is False:  #78 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def trialDivisionPrimeTo', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
            return None  #78 (line in Coconut source)

    _coconut_recursive_func_1 = trialDivisionPrimeTo  #78 (line in Coconut source)



__all__ = [  #91 (line in Coconut source)
    "isPrime",  #92 (line in Coconut source)
    "isCertifiedPrime",  #93 (line in Coconut source)
    "isFermatPP",  #94 (line in Coconut source)
    "isStrongFermatPP",  #95 (line in Coconut source)
    "bailliePSW",  #96 (line in Coconut source)
    "millerRabinV",  #97 (line in Coconut source)
    "trialDivisionPrimeTo"]  #98 (line in Coconut source)
